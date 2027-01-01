"""Exercise the three public entry points as installed skills, outside the checkout."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from src.skills.vibespec.scripts.spec_structure import parse_spec_file

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src/skills"
SOLO, PM, DEV = "vibespec", "vibespec-pm", "vibespec-dev"
LAYERS = ("L0-VISION.md", "L1-CONTRACTS.md", "L2-ARCHITECTURE.md")
DRAFT = {
    LAYERS[0]: "### VISION.DRAFTS\n- **SAVE**: Keep the last successful draft.\n",
    LAYERS[1]: "## CONTRACTS.EDIT\n- **SAVE**: A failed save MUST preserve the last draft.\n"
    "  > Covers L0: VISION.SAVE\n",
    LAYERS[2]: "### Components.Editor\nManages draft revisions.\n",
    "L3-RUNTIME/save.md": "## [workflow] SaveDraft\nImplements: [Component: COMPONENTS.Editor]\n"
    "**Steps**\n1. Attempt a save. Retain the previous draft on failure.\n",
}


def local_links(file):
    for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
        if not link.startswith(("#", "https:", "http:")):
            yield (file.parent / link.split("#")[0]).resolve(strict=True)


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class RoleSkills(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name).resolve()
        self.project = self.work / "draft editor"
        self.specs = self.project / "specs"
        for name, body in DRAFT.items():
            path = self.specs / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("---\nversion: 1.0.0\n---\n" + body)

    def export(self, skill):
        target = self.work / skill
        if not target.exists():
            shutil.copytree(SOURCE / skill, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        return target

    def command(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", *args], cwd=self.work, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def validate(self, skill, *flags, expected=0):
        return self.command(
            self.export(skill) / "scripts/validate.py", self.specs, *flags, expected=expected
        )

    # @verify_spec("CONTRACTS.COMPOSITION.REFERENCED_WORKFLOWS", mode="system")
    def test_solo_and_role_skills_consume_the_same_contract_and_procedures(self):
        root = ROOT / "specs"
        runtime_links = {link for f in (root / "L3-RUNTIME").glob("*.md") for link in local_links(f)}
        for role in (PM, DEV):
            child = root / role
            for filename in LAYERS:
                self.assertIn(child / filename, set(local_links(root / filename)))
            procedures = set((child / "L3-RUNTIME").glob("*.md"))
            self.assertTrue(procedures)
            self.assertLessEqual(procedures, runtime_links)
            for skill in (SOLO, role):
                refs = SOURCE / skill / "references" / role
                self.assertTrue(refs.samefile(child))
                self.assertLessEqual(
                    procedures | {child / LAYERS[1]}, set(local_links(SOURCE / skill / "SKILL.md"))
                )

    def test_each_tree_has_resolvable_role_and_component_bindings(self):
        helper = self.export(PM) / "scripts/validate.py"
        for root in (
            ROOT / "specs",
            self.export(PM) / "references" / PM,
            self.export(DEV) / "references" / DEV,
        ):
            with self.subTest(root=root):
                self.assertIn("0 errors, 0 warnings", self.command(helper, root))
                entities = set(parse_spec_file(root / LAYERS[2])["exports"])
                for file in (root / "L3-RUNTIME").glob("*.md"):
                    node = parse_spec_file(file)
                    linked = {ref["source_id"] for ref in node["references"]}
                    self.assertEqual(linked, set(node["exports"]), file)
                    self.assertLessEqual({ref["id"] for ref in node["references"]}, entities, file)

    # @verify_spec("CONTRACTS.SKILL_DISTRIBUTION.SKILL_MD", mode="system")
    def test_exports_are_self_contained_and_only_include_the_requested_roles(self):
        for name, roles in ((SOLO, {PM, DEV}), (PM, {PM}), (DEV, {DEV})):
            with self.subTest(name=name):
                skill = self.export(name)
                meta = yaml.safe_load((skill / "SKILL.md").read_text().split("---", 2)[1])
                self.assertEqual(meta["name"], name)
                self.assertTrue(meta["description"])
                self.assertEqual({p.name for p in (skill / "references").glob("vibespec-*")}, roles)
                self.assertEqual((skill / "scripts/bootstrap_impl.py").exists(), DEV in roles)
                self.assertEqual((skill / "references/testing_protocol.md").exists(), DEV in roles)
                self.assertEqual((skill / "assets/L1-CONTRACTS.md").exists(), PM in roles)
                for file in skill.rglob("*"):
                    self.assertFalse(file.is_symlink())
                    if file.suffix == ".md":
                        for link in local_links(file):
                            self.assertTrue(link.is_relative_to(skill), (file, link))

    # @verify_spec("CONTRACTS.PM.STRUCTURE_ONLY", mode="system")
    def test_pm_never_discovers_engineering_inputs(self):
        # Observe file and directory access in a separate interpreter, including
        # accidental discovery of tests placed below a specification root.
        for directory in (
            "tests/specs",
            "src",
            "reports",
            "specs/tests",
            "specs/archived",
            "specs/logs",
            "specs/ideas",
            "specs/src",
            "specs/reports",
        ):
            path = self.project / directory
            path.mkdir(parents=True)
            (path / "L1-CONTRACTS.md").write_bytes(b"\xff")
        (self.specs / "README.md").write_bytes(b"\xff")
        audit = """
import json, runpy, sys
from pathlib import Path
script, root, allowed = sys.argv[1:]
root = Path(root)
allowed = {root / f for f in json.loads(allowed)} | {root, root / "L3-RUNTIME"}
def check(event, args):
    if event in ("open", "os.scandir", "os.listdir") and isinstance(args[0], str):
        target = Path(args[0]).absolute()
        if target.is_relative_to(root.parent) and target not in allowed:
            raise AssertionError((event, target))
sys.addaudithook(check)
sys.argv = [script, str(root)]
runpy.run_path(script, run_name="__main__")
"""
        output = self.command(
            "-c", audit, self.export(PM) / "scripts/validate.py", self.specs, json.dumps(list(DRAFT))
        )
        self.assertIn("0 errors, 0 warnings", output)
        self.assertEqual(output, self.validate(SOLO, "--specs-only"))
        self.assertNotIn("Coverage", output)

    def test_pm_rejects_test_options_and_indirect_spec_files(self):
        self.validate(PM, "--tests-dir", "tests", expected=2)
        self.validate(SOLO, "--specs-only", "--project-prefix", "example", expected=2)
        target = self.project / "report.md"
        target.write_bytes(b"\xff")
        (self.specs / "L1-report.md").symlink_to(target)
        self.assertIn("indirect specification", self.validate(PM, expected=1))

    def test_pm_reports_structure_errors_and_warnings_independently(self):
        path = self.specs / LAYERS[1]
        path.write_text(path.read_text().replace("VISION.SAVE", "VISION.UNKNOWN"))
        self.assertIn("0 errors, 1 warnings", self.validate(PM))
        (self.specs / "L1-extra.md").write_text(path.read_text())
        self.assertIn("Duplicate ID", self.validate(PM, expected=1))

    # @verify_spec("CONTRACTS.DEV.EVIDENCE", mode="system")
    def test_only_engineering_discovers_markers_and_never_executes_them(self):
        tests = self.project / "tests/specs"
        tests.mkdir(parents=True)
        marker = tests / "test_save.py"
        marker.write_text('raise RuntimeError("do not execute")\n# @verify_spec("CONTRACTS.MISSING")\n')
        self.assertIn("0 errors, 0 warnings", self.validate(PM))
        for name in (DEV, SOLO):
            self.assertIn("Orphan @verify_spec", self.validate(name, expected=1))
        marker.write_text(
            '# @verify_spec("CONTRACTS.EDIT.SAVE", mode="system")\n'
            'def test_save():\n    raise RuntimeError("do not execute")\n'
        )
        for name in (DEV, SOLO):
            output = self.validate(name)
            self.assertIn("1/1", output)
            self.assertIn("Run the project tests", output)

    # @verify_spec("CONTRACTS.DEV.READ_ONLY", mode="system")
    # @verify_spec("CONTRACTS.DEV.SCAFFOLD", mode="system")
    def test_dev_bootstrap_protects_nested_specs_and_existing_implementation(self):
        nested = self.specs / "editor"
        nested.mkdir()
        (self.specs / LAYERS[1]).rename(nested / LAYERS[1])
        before = snapshot(self.specs)
        self.validate(DEV)
        args = [
            self.export(DEV) / "scripts/bootstrap_impl.py",
            "--repo-root",
            self.project,
            "--lang",
            "py",
        ]
        created = json.loads(self.command(*args))
        self.assertEqual(created["contract_sections"], ["CONTRACTS.EDIT"])
        self.assertTrue((self.project / "src").is_dir())
        self.assertTrue((self.project / "scripts/test-workflow.sh").is_file())
        self.assertTrue((self.project / "tests/e2e").is_dir())
        self.assertIn("1/1", self.validate(DEV))
        self.assertEqual(before, snapshot(self.specs))
        existing = snapshot(self.project)
        self.assertIn("already contains", self.command(*args, expected=1))
        self.assertEqual(existing, snapshot(self.project))

    def test_dev_and_solo_generate_identical_scaffolds_in_all_profiles(self):
        for profile in ("py", "js", "ts", "go", "rs", "cs"):
            with self.subTest(profile=profile):
                generated = []
                for name in (DEV, SOLO):
                    project = self.work / profile / name / "editor"
                    shutil.copytree(self.specs, project / "specs")
                    scripts = self.export(name) / "scripts"
                    self.command(scripts / "bootstrap_impl.py", "--repo-root", project, "--lang", profile)
                    report = self.command(
                        scripts / "validate.py", project / "specs", "--tests-dir", "tests/e2e"
                    )
                    self.assertIn("1/1", report)
                    self.assertIn("Phase 1 (Skeletons): 1", report)
                    self.assertEqual(snapshot(project / "specs"), snapshot(self.specs))
                    generated.append(snapshot(project))
                self.assertEqual(*generated)
