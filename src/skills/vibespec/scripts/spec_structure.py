#!/usr/bin/env python3
"""Shared structural validation and standalone PM command. No engineering inputs."""

import argparse
import os
import re
import sys
from pathlib import Path

import yaml


def extract_rules_from_l1(references: dict) -> list:
    """Collect rules across split L1 files. Invalid declarations must be visible."""
    rules = []
    for path, spec in references.items():
        if spec["layer"] != 1:
            continue
        for item_id, item in spec["items"].items():
            if item_id.split(".")[-1] != "VIBE_SPEC_RULES":
                continue
            match = re.search(r"^[ \t]*```ya?ml[ \t]*\n(.*?)\n[ \t]*```", item["body"], re.S | re.M)
            prefix = f"{path}: {item_id}"
            if not match:
                raise ValueError(f"{prefix}: expected a complete fenced YAML block")
            try:
                data = yaml.safe_load(match.group(1))
            except yaml.YAMLError as exc:
                raise ValueError(f"{prefix}: invalid YAML: {exc}") from exc
            if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
                raise ValueError(f"{prefix}: expected a rules list")
            for i, rule in enumerate(data["rules"], 1):
                location = f"{prefix} rule {i}"
                if not isinstance(rule, dict) or str(rule.get("layer")) not in {
                    "0",
                    "1",
                    "2",
                    "3",
                    "all",
                }:
                    raise ValueError(f"{location}: expected a mapping with layer 0..3 or all")
                if rule.get("severity", "warning") not in ("warning", "error"):
                    raise ValueError(f"{location}: unknown severity")
                if not isinstance(rule.get("match_header", ""), str):
                    raise ValueError(f"{location}: match_header must be a string")
                kind = rule.get("type")
                if kind == "forbidden_terms":
                    terms = rule.get("terms")
                    if (
                        not isinstance(terms, list)
                        or not terms
                        or not all(isinstance(t, str) and t for t in terms)
                    ):
                        raise ValueError(f"{location}: expected non-empty terms")
                elif kind in ("forbidden_pattern", "required_pattern"):
                    if not isinstance(rule.get("pattern"), str) or not rule["pattern"]:
                        raise ValueError(f"{location}: a pattern is required")
                    try:
                        re.compile(rule["pattern"])
                    except re.error as exc:
                        raise ValueError(f"{location}: invalid pattern: {exc}") from exc
                else:
                    raise ValueError(f"{location}: unknown rule type {kind!r}")
                rules.append(rule)
    return rules


def is_testable_l1_contract(item_id: str, l1_ids: set[str]) -> bool:
    """Tests map to concrete L1 contract leaves, not grouping sections."""
    if not item_id.startswith("CONTRACTS."):
        return False
    child_prefix = item_id + "."
    return not any(other_id.startswith(child_prefix) for other_id in l1_ids if other_id != item_id)


def extract_covers_l0_targets(body: str) -> set[str]:
    targets = set()
    for cov_match in re.finditer(r">\s*Covers\s+L0:\s*(.+)", body or ""):
        for cov_id in re.split(r"[,;]\s*", cov_match.group(1).strip()):
            normalized = cov_id.strip().strip("`")
            if normalized:
                targets.add(normalized)
    return targets


def apply_custom_rules(rules: list, references: dict) -> tuple:
    """Apply project-specific rules extracted from L1."""
    errors, warnings = [], []
    for rule in rules:
        rule_id = rule.get("id", "UNKNOWN")
        layer = rule.get("layer")
        rule_type = rule.get("type")
        severity = rule.get("severity", "warning")
        message = rule.get("description", f"Rule {rule_id} violation")

        for spec_id, data in references.items():
            if layer != "all" and str(data["layer"]) != str(layer):
                continue

            for item_id, item_data in data.get("items", {}).items():
                header = item_data.get("header", "")
                body = item_data.get("body", "")
                match_header = rule.get("match_header")
                if match_header and not any(
                    label in header for label in match_header.split("|") if label
                ):
                    continue

                violation = False
                if rule_type == "forbidden_terms":
                    for term in rule.get("terms", []):
                        if term in body:
                            violation = True
                            break
                elif rule_type == "forbidden_pattern":
                    pattern = rule.get("pattern", "")
                    if pattern and re.search(pattern, body):
                        violation = True
                elif rule_type == "required_pattern":
                    pattern = rule.get("pattern", "")
                    if pattern and not re.search(pattern, body):
                        violation = True

                if violation:
                    msg = f"{spec_id}: {message}. Item `{item_id}`."
                    if severity == "error":
                        errors.append(msg)
                    else:
                        warnings.append(msg)
    return errors, warnings


def normalize_l2_id(value: str) -> str:
    """Use a canonical namespace while preserving domain and entity spelling."""
    namespace, dot, suffix = value.partition(".")
    if namespace.upper() in {"ROLES", "COMPONENTS"}:
        return namespace.upper() + dot + suffix
    return value


def parse_spec_file(spec_file: Path) -> dict:
    """Parse spec file, deriving layer/id from filename OR directory."""
    filename = spec_file.stem
    layer, spec_id = None, None

    match = re.match(r"L(\d+)-(\w+)", filename)
    if match:
        layer, spec_id = int(match.group(1)), match.group(2)
    else:
        parent_name = spec_file.parent.name
        match_parent = re.match(r"L(\d+)-(\w+)", parent_name)
        if match_parent:
            layer, spec_id = int(match_parent.group(1)), match_parent.group(2)
        else:
            return None

    if layer not in (0, 1, 2, 3):
        return None
    content = spec_file.read_text(encoding="utf-8")
    fm_match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    version, body_start = None, 0
    if fm_match:
        fm_text = fm_match.group(1)
        version_match = re.search(r"version:\s*([\d.]+)", fm_text)
        version = version_match.group(1) if version_match else None
        body_start = fm_match.end()

    body = content[body_start:]
    exports, references, items = [], [], {}
    current_export, current_h2, current_h3 = None, None, None
    lines = body.split("\n")
    in_code_block = False

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_code_block = not in_code_block
            if current_export and current_export in items:
                items[current_export]["body"] += line + "\n"
            continue
        if in_code_block:
            if current_export and current_export in items:
                items[current_export]["body"] += line + "\n"
            continue

        h2_match = re.match(r"^## (?:\[([\w]+)\] )?([\w.]+)", stripped)
        if h2_match:
            hid = h2_match.group(2)
            current_h2, current_h3 = hid, None
            if (
                re.match(r"^[A-Z0-9_.]+$", hid) or layer == 3
            ):  # Only export if it looks like an ID (or L3)
                full_id = f"{spec_id}.{hid}" if not hid.startswith(spec_id) else hid
                if layer == 1:
                    full_id = hid
                if layer == 3:
                    full_id = hid
                current_export = full_id
                exports.append(full_id)
                items[full_id] = {"header": stripped, "body": "", "line": i + 1}
            else:
                current_export = None
            continue

        if stripped.startswith("### "):
            if layer == 3:
                if current_export and current_export in items:
                    items[current_export]["body"] += line + "\n"
                continue
            hid = stripped[4:].strip()
            if layer == 2:
                hid = normalize_l2_id(hid)
            current_h3 = hid
            if re.match(r"^[a-zA-Z0-9_.]+$", hid):
                full_id = f"{spec_id}.{hid}" if not hid.startswith(spec_id) else hid
                if layer == 2 and (hid.startswith("ROLES.") or hid.startswith("COMPONENTS.")):
                    full_id = hid
                if layer == 0 and hid.startswith("VISION."):
                    full_id = hid
                current_export = full_id
                exports.append(full_id)
                items[full_id] = {"header": stripped, "body": "", "line": i + 1}
            else:
                current_export = None
            continue

        if stripped.startswith("#### "):
            if layer == 3:
                if current_export and current_export in items:
                    items[current_export]["body"] += line + "\n"
                continue
            hid = stripped[5:].strip()
            parent = current_h3 or current_h2
            if re.match(r"^[a-zA-Z0-9_.]+$", hid):
                full_id = f"{parent}.{hid}" if layer == 2 and parent else f"{spec_id}.{hid}"
                current_export = full_id
                exports.append(full_id)
                items[full_id] = {"header": stripped, "body": "", "line": i + 1}
            else:
                current_export = None
            continue

        list_match = re.match(r"^(?:\d+\.|-)\s+\*\*([A-Z0-9_.]+)\*\*", stripped)
        if list_match:
            hid = list_match.group(1)
            parent = current_h3 or current_h2
            if re.match(r"^[a-zA-Z0-9_.]+$", hid):
                full_id = f"{parent}.{hid}" if parent else f"{spec_id}.{hid}"
                if layer == 0:
                    full_id = f"{spec_id}.{hid}"
                current_export = full_id
                exports.append(full_id)
                items[full_id] = {"header": stripped, "body": "", "line": i + 1}
            else:
                current_export = None
            continue

        if current_export and current_export in items:
            items[current_export]["body"] += line + "\n"
            impl_matches = re.findall(r"Implements:\s*\[(?:Role|Component):\s*([A-Z][\w.]+)\]", line)
            impl_matches.extend(re.findall(r"_Implements:\s*([A-Z][\w.]+)_", line))
            for impl_id in impl_matches:
                references.append(
                    {
                        "id": normalize_l2_id(impl_id),
                        "weight": 100,
                        "line": i + 1,
                        "source_id": current_export,
                    }
                )

    return {
        "layer": layer,
        "id": spec_id,
        "version": version,
        "exports": exports,
        "references": references,
        "file": str(spec_file),
        "items": items,
        "body": body,
    }


def iter_spec_files(root: Path):
    """Stay within the chosen tree, pruning non-normative directories before traversal."""
    excluded = {"archive", "archived", "archives", "build", "ideas", "logs", "reports", "src", "tests"}
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d.lower() not in excluded)
        for name in sorted(names):
            if name.endswith(".md") and not name.startswith("."):
                yield Path(folder) / name


def validate_structure(references_dir: Path) -> tuple:
    """Collect the complete specification tree before resolving any references."""
    errors, warnings = [], []
    references = {}
    for spec_file in iter_spec_files(references_dir):
        relative = spec_file.relative_to(references_dir)
        if spec_file.is_symlink():
            if re.match(r"^L[0-3]-", spec_file.name) or re.match(r"^L[0-3]-", spec_file.parent.name):
                errors.append(f"Cannot validate an indirect specification file: {relative}.")
            continue
        result = parse_spec_file(spec_file)
        if result:
            references[str(spec_file)] = result

    if not references:
        errors.append(f"No recognizable L0-L3 specifications found in {references_dir}.")
    exports_map = {}
    l1_ids = set()
    for file_path, data in references.items():
        for exp in data["exports"]:
            if exp in exports_map:
                errors.append(f"Duplicate ID: {exp} (in {file_path} and {exports_map[exp]})")
            exports_map[exp] = file_path

        if data["layer"] == 1:
            l1_ids.update(item_id for item_id in data["items"] if item_id.startswith("CONTRACTS."))

    testable_ids = {item_id for item_id in l1_ids if is_testable_l1_contract(item_id, l1_ids)}

    # Index each L1 document once, including annotations at section level.
    explicit_l0_coverage = set()
    for data in references.values():
        if data["layer"] == 1:
            explicit_l0_coverage.update(extract_covers_l0_targets(data["body"]))

    # Structural L1-L0 Traceability (Section Level)
    for file_path, data in references.items():
        if data["layer"] == 1:
            for item_id, item_data in data["items"].items():
                if item_id not in testable_ids:
                    continue
                explicit_targets = extract_covers_l0_targets(item_data.get("body", ""))
                if explicit_targets:
                    missing_targets = sorted(
                        target for target in explicit_targets if target not in exports_map
                    )
                    if missing_targets:
                        warnings.append(
                            f"Traceability break: `{item_id}` references missing L0 item(s): "
                            + ", ".join(missing_targets)
                            + "."
                        )
                    continue
                leaf_name = item_id.rsplit(".", 1)[-1]
                if leaf_name != "SCOPE" and f"VISION.{leaf_name}" not in exports_map:
                    warnings.append(f"Traceability break: `{item_id}` has no corresponding L0 item.")
        if data["layer"] == 0:
            for item_id, item_data in data["items"].items():
                header = item_data["header"]
                if item_id.startswith("VISION.") and header.startswith("## "):
                    warnings.append(
                        f"L0 Structure Warning: `{item_id}` is using legacy H2 (`##`) form. Prefer H3 (`###`) headings for specific L0 content."
                    )
                elif item_id.startswith("VISION.") and re.match(r"^(?:\d+\.|-)\s+\*\*", header):
                    if re.search(r"\((?:HOLD(?:,\s*)?)?Context\)", header, re.IGNORECASE):
                        continue
                    suffix = item_id.removeprefix("VISION.")
                    if item_id in explicit_l0_coverage or suffix in explicit_l0_coverage:
                        continue
                    if not any(key.endswith((f".{suffix}", f".{suffix}_CMD")) for key in l1_ids):
                        errors.append(
                            f"L0_L1_COVERAGE Error: L0 bullet item `{item_id}` has no tracking coverage in L1. Every substantive L0 item MUST have a corresponding L1 Contract."
                        )

    # L3 Detailed Quality Checks
    for file_path, data in references.items():
        if data["layer"] != 3:
            continue
        for item_id, item_data in data["items"].items():
            header, body = item_data["header"], item_data["body"]
            if "[interface]" in header or "[algorithm]" in header:
                if "**Rationale**" not in body:
                    warnings.append(f"L3 Quality: `{item_id}` missing `**Rationale**` block.")
                if "```" not in body:
                    warnings.append(f"L3 Quality: `{item_id}` missing type signature (code block).")
            elif "[decision]" in header:
                if "|" not in body and "- " not in body and not re.search(r"\d+\.", body):
                    warnings.append(
                        f"L3 Quality: `{item_id}` (Decision) must be structured (Table or List)."
                    )
            elif "[workflow]" in header:
                if "**Steps" not in body:
                    warnings.append(f"L3 Quality: `{item_id}` (Workflow) missing `**Steps**...` section.")

    try:
        custom_rules = extract_rules_from_l1(references)
    except ValueError as exc:
        errors.append(str(exc))
        custom_rules = []
    if custom_rules:
        ce, cw = apply_custom_rules(custom_rules, references)
        errors.extend(ce)
        warnings.extend(cw)

    return errors, warnings, l1_ids


def check_specs_only(specs: Path) -> int:
    if not specs.is_dir():
        print(f"Missing specs directory: {specs}", file=sys.stderr)
        return 1
    errors, warnings, _ = validate_structure(specs)
    print("VibeSpec structural validation (specifications only)")
    for error in errors:
        print(f"ERROR: {error}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return int(bool(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate only the selected L0–L3 specification tree.")
    parser.add_argument("specs_dir", type=Path, nargs="?", default=Path("specs"))
    return check_specs_only(parser.parse_args().specs_dir)


if __name__ == "__main__":
    sys.exit(main())
