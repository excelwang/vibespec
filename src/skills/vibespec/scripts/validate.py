#!/usr/bin/env python3
"""
Vibespec Unified Validator & Auditor
Enforces structural standards and implementation coverage.
"""

import argparse
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

if __package__:
    from . import spec_structure
else:
    import spec_structure

# Keep the structural API available at the original import path.
apply_custom_rules = spec_structure.apply_custom_rules
extract_covers_l0_targets = spec_structure.extract_covers_l0_targets
extract_rules_from_l1 = spec_structure.extract_rules_from_l1
is_testable_l1_contract = spec_structure.is_testable_l1_contract
normalize_l2_id = spec_structure.normalize_l2_id
parse_spec_file = spec_structure.parse_spec_file
validate_structure = spec_structure.validate_structure


SUPPORTED_TEST_EXTENSIONS = {'.py', '.js', '.ts', '.go', '.rs', '.cs'}
IMPORT_CHECK_EXTENSIONS = {'.py', '.js', '.ts', '.go', '.rs'}
IGNORED_TEST_DIRS = {
    'bin',
    'obj',
    '.git',
    '.hg',
    '.svn',
    '.pytest_cache',
    'node_modules',
    'target',
    '.venv',
    'venv',
}
STATUS_ORDER = {"skeleton": 1, "logic": 2, "system": 3}
VERIFY_SPEC_PATTERNS = [
    re.compile(r'(?m)^\s*@verify_spec\(\s*["\']([^"\']+)["\'](?:\s*,\s*mode\s*=\s*["\']([^"\']+)["\'])?'),
    re.compile(
        r'(?m)^\s*(?://|#)\s*@verify_spec\(\s*["\']([^"\']+)["\'](?:\s*,\s*mode\s*=\s*["\']([^"\']+)["\'])?'
    ),
    re.compile(
        r'(?m)^\s*#\[\s*verify_spec\(\s*["\']([^"\']+)["\'](?:\s*,\s*mode\s*=\s*["\']([^"\']+)["\'])?'
    ),
]


def is_ignored_test_path(path: Path) -> bool:
    return any(part in IGNORED_TEST_DIRS for part in path.parts)


def iter_test_files(tests_root: Path, extensions: set) -> iter:
    if not tests_root.exists():
        return
    for test_file in tests_root.rglob("*"):
        if test_file.is_dir() or is_ignored_test_path(test_file.relative_to(tests_root)):
            continue
        if test_file.suffix.lower() in extensions:
            yield test_file


def has_supported_test_files(tests_root: Path) -> bool:
    return any(True for _ in iter_test_files(tests_root, SUPPORTED_TEST_EXTENSIONS))


def resolve_tests_root(references_dir: Path, requested_tests_dir: Path) -> tuple:
    warnings = []
    project_root = references_dir.parent
    candidates = [requested_tests_dir]

    sibling_tests = project_root / "tests"
    if sibling_tests != requested_tests_dir:
        candidates.append(sibling_tests)

    default_specs_tests = sibling_tests / "specs"
    if default_specs_tests not in candidates:
        candidates.append(default_specs_tests)

    for candidate in candidates:
        if has_supported_test_files(candidate):
            if candidate != requested_tests_dir:
                warnings.append(
                    f"Test discovery fallback: `{requested_tests_dir}` had no supported test files; using `{candidate}`."
                )
            return candidate, warnings

    if requested_tests_dir.exists():
        warnings.append(
            f"Test discovery warning: `{requested_tests_dir}` contains no supported test files."
        )
    else:
        warnings.append(
            f"Test discovery warning: `{requested_tests_dir}` does not exist and no fallback test directory with supported files was found."
        )
    return requested_tests_dir, warnings


def read_text_if_possible(path: Path) -> str | None:
    try:
        return path.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        return None


def merge_test_status(test_metadata: dict, spec_id: str, status: str):
    current = test_metadata.get(spec_id)
    if current is None or STATUS_ORDER.get(status, 0) > STATUS_ORDER.get(current, 0):
        test_metadata[spec_id] = status


def is_l1_contract_id(item_id: str, l1_ids: set[str]) -> bool:
    """@verify_spec may anchor a suite to a grouping contract without counting as leaf coverage."""
    return item_id.startswith('CONTRACTS.') and item_id in l1_ids


def is_skip_like_content(content: str) -> bool:
    lowered = content.lower()
    return (
        "self.skipTest" in content
        or "pytest.skip" in content
        or "#[ignore" in content
        or "todo!(" in content
        or "t.skip(" in lowered
        or "t.skipnow(" in lowered
        or "skip =" in lowered
        or "skip=" in lowered
        or "notimplementederror(" in lowered
        or "notimplementedexception" in lowered
        or "pending implementation" in lowered
    )


def decorator_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def scan_python_verify_spec_annotations(content: str) -> list:
    matches = []
    try:
        tree = ast.parse(content)
    except SyntaxError:
        return matches

    functions = [
        node for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]
    # Comments can coexist with decorators. Exclude text in example strings and
    # use the owning test body, so an adjacent skipped test cannot downgrade it.
    for token in tokenize.generate_tokens(io.StringIO(content).readline):
        if token.type != tokenize.COMMENT:
            continue
        mark = VERIFY_SPEC_PATTERNS[1].match(token.string)
        if not mark:
            continue
        line = token.start[0]
        owners = [fn for fn in functions if fn.lineno <= line <= fn.end_lineno]
        if not owners:
            owners = [fn for fn in functions if fn.lineno == line + 1]
        owner = min(owners, key=lambda fn: fn.end_lineno - fn.lineno, default=None)
        body = ast.get_source_segment(content, owner) if owner else ''
        mode = mark.group(2) or 'logic'
        matches.append((mark.group(1), 'skeleton' if is_skip_like_content(body or '') else mode))

    for node in functions:
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call):
                continue
            if decorator_name(decorator.func) != "verify_spec":
                continue
            if not decorator.args:
                continue
            first_arg = decorator.args[0]
            if not isinstance(first_arg, ast.Constant) or not isinstance(first_arg.value, str):
                continue
            spec_id = first_arg.value
            mode = "logic"
            for keyword in decorator.keywords:
                if (
                    keyword.arg == "mode"
                    and isinstance(keyword.value, ast.Constant)
                    and isinstance(keyword.value.value, str)
                ):
                    mode = keyword.value.value
                    break
            node_source = ast.get_source_segment(content, node) or ""
            matches.append((spec_id, "skeleton" if is_skip_like_content(node_source) else mode))
    return matches


def scan_test_file_verify_specs(test_file: Path, content: str) -> list:
    if test_file.suffix.lower() == '.py':
        return scan_python_verify_spec_annotations(content)
    return scan_verify_spec_annotations(content)


def scan_verify_spec_annotations(content: str) -> list:
    matches = []
    for pattern in VERIFY_SPEC_PATTERNS:
        for match in pattern.finditer(content):
            spec_id = match.group(1)
            mode = match.group(2) or "logic"
            next_block = content[match.end() : match.end() + 500]
            is_skeleton = is_skip_like_content(next_block)
            matches.append((spec_id, "skeleton" if is_skeleton else mode))
    return matches


def scan_csharp_contract_methods(content: str) -> list:
    matches = []
    pattern = re.compile(
        r'\[(?:Fact|Theory)(?:Attribute)?(?P<args>\s*\([^)]*\))?\]\s*'
        r'(?:\[[^\]]+\]\s*)*'
        r'public\s+(?:async\s+)?(?:void|Task(?:<[^>]+>)?)\s+'
        r'Contracts_(?P<section>SCOPE|NON_GOAL)_(?P<name>[A-Z0-9_]+)\s*\(',
        re.MULTILINE,
    )
    for match in pattern.finditer(content):
        section = match.group('section')
        name = match.group('name')
        args = match.group('args') or ""
        status = "skeleton" if "Skip" in args else "logic"
        matches.append((f"CONTRACTS.{section}.{name}", status))
    return matches


def scan_existing_tests(tests_root: Path) -> dict:
    """Scan tests and identify implementation phases (Skeleton, Logic, System)."""
    test_metadata = {}
    for test_file in iter_test_files(tests_root, SUPPORTED_TEST_EXTENSIONS):
        content = read_text_if_possible(test_file)
        if content is None:
            continue

        for spec_id, status in scan_test_file_verify_specs(test_file, content):
            merge_test_status(test_metadata, spec_id, status)

        if test_file.suffix.lower() == '.cs':
            for spec_id, status in scan_csharp_contract_methods(content):
                merge_test_status(test_metadata, spec_id, status)
    return test_metadata


def collect_verify_spec_refs(tests_root: Path) -> dict:
    """Collect all @verify_spec references and their source files."""
    refs = {}
    for test_file in iter_test_files(tests_root, SUPPORTED_TEST_EXTENSIONS):
        content = read_text_if_possible(test_file)
        if content is None:
            continue
        for spec_id, _status in scan_test_file_verify_specs(test_file, content):
            refs.setdefault(spec_id, set()).add(test_file.name)
    return refs


def collect_csharp_contract_method_refs(tests_root: Path) -> dict:
    """Collect inferred L1 contract references from C# xUnit naming convention."""
    refs = {}
    for test_file in iter_test_files(tests_root, {'.cs'}):
        content = read_text_if_possible(test_file)
        if content is None:
            continue
        for spec_id, _status in scan_csharp_contract_methods(content):
            refs.setdefault(spec_id, set()).add(test_file.name)
    return refs


def validate_references(
    references_dir: Path, tests_dir: Path = None, project_prefix: str = None, allowed_imports: str = None
) -> tuple:
    errors, warnings, l1_ids = validate_structure(references_dir)
    testable_ids = {spec_id for spec_id in l1_ids if is_testable_l1_contract(spec_id, l1_ids)}
    coverage = {
        'total': 0,
        'system': 0,
        'logic': 0,
        'skeletons': 0,
        'implemented': 0,
        'missing_ids': set(),
    }
    if tests_dir:
        effective_tests_dir, discovery_warnings = resolve_tests_root(references_dir, tests_dir)
        warnings.extend(discovery_warnings)
        coverage['tests_dir'] = str(effective_tests_dir)
        test_metadata = scan_existing_tests(effective_tests_dir)
        verify_refs = collect_verify_spec_refs(effective_tests_dir)
        inferred_contract_refs = collect_csharp_contract_method_refs(effective_tests_dir)

        system_ids = {sid for sid, status in test_metadata.items() if status == "system"}
        logic_ids = {sid for sid, status in test_metadata.items() if status == "logic"}
        skel_ids = {sid for sid, status in test_metadata.items() if status == "skeleton"}

        actual_system = testable_ids.intersection(system_ids)
        actual_logic = testable_ids.intersection(logic_ids) - actual_system
        actual_skel = testable_ids.intersection(skel_ids) - (actual_system | actual_logic)
        miss_ids = testable_ids - (actual_system | actual_logic | actual_skel)

        coverage.update(
            {
                'total': len(testable_ids),
                'system': len(actual_system),
                'logic': len(actual_logic),
                'skeletons': len(actual_skel),
                'implemented': len(actual_system | actual_logic),
                'missing_ids': miss_ids,
            }
        )

        for ref_id, filenames in sorted(verify_refs.items()):
            if not is_l1_contract_id(ref_id, l1_ids):
                names = ", ".join(sorted(filenames))
                errors.append(
                    f"Orphan @verify_spec: `{ref_id}` is referenced in {names} but no active L1 contract exports that ID."
                )

        for ref_id, filenames in sorted(inferred_contract_refs.items()):
            if not is_l1_contract_id(ref_id, l1_ids):
                names = ", ".join(sorted(filenames))
                errors.append(
                    f"Orphan C# contract test: `{ref_id}` is inferred from {names} but no active L1 contract exports that ID."
                )

    if tests_dir and project_prefix and allowed_imports:
        effective_tests_dir, _ = resolve_tests_root(references_dir, tests_dir)
        for test_file in iter_test_files(effective_tests_dir, IMPORT_CHECK_EXTENSIONS):
            content = read_text_if_possible(test_file)
            if content is None:
                continue

            imports = []
            imports.extend(re.findall(r'^\s*use\s+([a-zA-Z0-9_:]+)', content, re.MULTILINE))
            imports.extend(re.findall(r'^\s*from\s+([a-zA-Z0-9_\.]+)', content, re.MULTILINE))
            imports.extend(re.findall(r'^\s*import\s+([a-zA-Z0-9_\.]+)', content, re.MULTILINE))

            for imp in imports:
                if imp.startswith(project_prefix):
                    if not re.search(allowed_imports, imp):
                        errors.append(
                            f"Black-Box Violation in {test_file.name}: Import `{imp}` is an internal path not matching allowed pattern `{allowed_imports}`."
                        )

    return errors, warnings, coverage


def main():
    parser = argparse.ArgumentParser(description="Unified Vibespec Validator & Auditor")
    parser.add_argument('specs_dir', nargs='?', default='./specs')
    parser.add_argument(
        '--specs-only', action='store_true', help='Only validate L0–L3, without looking for tests'
    )
    parser.add_argument('--tests-dir', help='Test tree for coverage (default: tests/specs)')
    parser.add_argument(
        '--project-prefix', help='Prefix of project modules for black-box test enforcement (e.g. datanix)'
    )
    parser.add_argument('--allowed-imports', help='Regex pattern for allowed project imports in L1 tests')
    args = parser.parse_args()
    specs_p = Path(args.specs_dir)
    if args.specs_only:
        if any(arg is not None for arg in (args.tests_dir, args.project_prefix, args.allowed_imports)):
            parser.error("--specs-only cannot be combined with test or import options")
        return spec_structure.check_specs_only(specs_p)
    raw_tests_p = Path(args.tests_dir or './tests/specs')
    tests_p = raw_tests_p if raw_tests_p.is_absolute() else specs_p.parent / raw_tests_p
    if not specs_p.is_dir():
        print(f"Missing specs directory: {specs_p}", file=sys.stderr)
        return 1

    print("=== Vibespec Unified Validator ===\n")
    errors, warnings, coverage = validate_references(
        specs_p, tests_p, args.project_prefix, args.allowed_imports
    )
    print("✔️  Step 1: Structural Validation")
    for e in errors:
        print(f"   ❌ ERROR: {e}")
    for w in warnings:
        print(f"   ⚠️  WARNING: {w}")
    if not errors and not warnings:
        print("   ✅ Specs are structurally valid.")

    print("\n📊 Step 2: L1 Contract Test Coverage Audit")
    if coverage['total'] > 0:
        total = coverage['total']
        system = coverage['system']
        logic = coverage['logic']
        skel = coverage['skeletons']

        pct_system = system / total * 100
        pct_logic = logic / total * 100
        pct_traced = (system + logic + skel) / total * 100

        if coverage.get('tests_dir'):
            print(f"   Tests Dir: {coverage['tests_dir']}")
        print(f"   Traceability (Phase 1): {system + logic + skel}/{total} ({pct_traced:.1f}%)")
        print(f"   Logic Verif  (Phase 2): {logic}/{total} ({pct_logic:.1f}%)")
        print(f"   System Verif (Phase 3): {system}/{total} ({pct_system:.1f}%)")
        print(f"   - Phase 1 (Skeletons): {skel}")
        print(f"   - Phase 2 (Logic/Mock): {logic}")
        print(f"   - Phase 3 (System/E2E): {system}")

        if coverage['missing_ids']:
            print("   Missing Impl:")
            for mid in sorted(list(coverage['missing_ids']))[:5]:
                print(f"      - {mid}")
    else:
        print("   ⏭️  No testable L1 items found.")

    print("\n🚀 Actionable Guidance:")
    if errors:
        print("   👉 [CRITICAL] Fix structural ERRORS in Step 1 before proceeding.")
    elif warnings:
        print("   👉 [WARNING] Review Step 1 warnings to ensure spec quality and traceability.")

    if coverage['total'] > 0:
        if coverage['missing_ids']:
            print("   👉 [TRACEABILITY] Generate missing test skeletons for L1 contracts.")
        elif coverage['skeletons'] > 0:
            print(f"   👉 [LOGIC] Implement Phase 2 assertions for {coverage['skeletons']} skeletons.")
        elif coverage['logic'] > 0:
            print(
                f"   👉 [SYSTEM] Promote {coverage['logic']} Phase 2 tests to Phase 3 System/E2E verification."
            )
        elif pct_system == 100:
            print(
                "   👉 [COMPLETE] All L1 leaves have system markers. Run the project tests to verify behavior."
            )

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
