"""Black-box checks against throwaway projects from outside the skill directory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest


SCRIPTS = Path(__file__).resolve().parents[2] / "src/skills/vibespec/scripts"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.project = self.base / "demo project"
        self.specs = self.project / "specs"
        self.specs.mkdir(parents=True)
        self.tests = self.project / "tests/specs"
        self.tests.mkdir(parents=True)

    def run_tool(self, name, *args):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / name), *args],
            cwd=self.base, text=True, capture_output=True,
        )

    def spec(self, name, content):
        path = self.specs / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("---\nversion: 1.0.0\n---\n" + content, encoding="utf-8")

    def validate(self):
        return self.run_tool("validate.py", self.specs)

    def test_anchors_from_every_l1_file_are_counted(self):
        self.spec("L1-CONTRACTS/01-read.md", "## CONTRACTS.READ\n- **OPEN**: Read.\n")
        self.spec("L1-CONTRACTS/02-edit.md", "## CONTRACTS.EDIT\n- **SAVE**: Save.\n")
        (self.tests / "test_pairs.py").write_text(
            '@verify_spec("CONTRACTS.READ.OPEN", mode="system")\n'
            'def test_open():\n    assert open_record()\n'
            'def test_save():\n    # @verify_spec("CONTRACTS.EDIT.SAVE", mode="skeleton")\n'
            '    pytest.skip("pending")\n', encoding='utf-8')
        run = self.validate()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn("2/2 (100.0%)", run.stdout)
        self.assertIn("Phase 3 (System/E2E): 1", run.stdout)
        self.assertIn("Phase 1 (Skeletons): 1", run.stdout)

    def test_unresolved_anchor_without_l1_is_reported(self):
        self.spec("L0-VISION.md", "### VISION.SCOPE\n")
        (self.tests / "test_old.py").write_text('# @verify_spec("CONTRACTS.OLD")\n', encoding="utf-8")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertIn("Orphan @verify_spec", run.stdout)
        self.assertNotIn("Traceback", run.stderr)

    def test_empty_or_unrecognized_directory_is_not_valid(self):
        self.spec("README.md", "Notes only.\n")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertIn("No recognizable", run.stdout + run.stderr)

    def test_custom_rules_in_a_second_file_are_enforced(self):
        self.spec("L1-CONTRACTS/01-core.md", "## CONTRACTS.CORE\n")
        self.spec("L1-CONTRACTS/02-rules.md",
                  "## CONTRACTS.VIBE_SPEC_RULES\n```yaml\nrules:\n"
                  "  - {id: LOCAL, layer: 3, type: forbidden_terms, terms: [forbidden], severity: error}\n```\n")
        self.spec("L3-RUNTIME.md", "## [workflow] Save\n**Steps**\nforbidden\n")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertIn("LOCAL", run.stdout)

    def test_rule_header_alternatives_match_either_type(self):
        # @verify_spec("CONTRACTS.CUSTOM_RULES.RULE_FILE", mode="system")
        self.spec("L1-CONTRACTS.md",
                  "## CONTRACTS.VIBE_SPEC_RULES\n```yaml\nrules:\n"
                  "  - {id: BY_TYPE, layer: 3, type: forbidden_terms, match_header: 'PROMPT_NATIVE|PROMPT_FALLBACK', "
                  "terms: [forbidden], severity: error}\n```\n")
        self.spec("L3-RUNTIME.md",
                  "## [workflow] Write [Type: PROMPT_FALLBACK]\n**Steps**\nforbidden\n"
                  "## [workflow] Read [Type: SCRIPT]\n**Steps**\nforbidden\n")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertEqual(run.stdout.count("BY_TYPE"), 1)
        self.assertIn("Write", run.stdout)

    def test_unclosed_rule_fence_is_reported(self):
        self.spec("L1-CONTRACTS.md", "## CONTRACTS.VIBE_SPEC_RULES\n```yaml\nrules: []\n")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertIn("VIBE_SPEC_RULES", run.stdout)

    def test_malformed_rule_fails_with_a_diagnostic(self):
        # @verify_spec("CONTRACTS.CUSTOM_RULES.RULE_SCHEMA", mode="system")
        self.spec("L1-CONTRACTS.md", "## CONTRACTS.VIBE_SPEC_RULES\n```yaml\nrules: [\n```\n")
        run = self.validate()
        self.assertEqual(run.returncode, 1)
        self.assertIn("VIBE_SPEC_RULES", run.stdout)
        self.assertNotIn("Traceback", run.stderr)

    def make_project(self):
        self.spec("L0-VISION.md", "### Scope\n- **SAVE**: Save a draft.\n")
        self.spec("L1-CONTRACTS.md", "## CONTRACTS.EDIT\n- **SAVE**: Save a draft.\n")
        self.spec("L2-ARCHITECTURE.md", "## COMPONENTS\n### COMPONENTS.Editor\nHandles drafts.\n")
        self.spec("L3-RUNTIME.md", "## [workflow] Save\nImplements: [Component: COMPONENTS.Editor]\n**Steps**\n1. Write.\n")

    def bootstrap(self):
        return self.run_tool("bootstrap_impl.py", "--repo-root", self.project, "--lang", "py")

    def test_template_headings_and_l3_bindings_survive_bootstrap(self):
        self.make_project()
        self.spec("L2-ARCHITECTURE.md",
                  "## COMPONENTS\n### Components.Core\n#### DraftStore\n**Component**: Store drafts.\n"
                  "## ROLES\n### Roles.Workflow\n#### Editor\n**Role**: Approve edits.\n")
        self.spec("L3-RUNTIME.md",
                  "## [workflow] SaveDraft\nImplements: [Component: COMPONENTS.Core.DraftStore]\n**Steps**\n1. Write.\n"
                  "## [decision] AcceptDraft\nImplements: [Role: Roles.Workflow.Editor]\n- Accept valid edits.\n")
        run = self.bootstrap()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(set(json.loads(run.stdout)["modules"]), {"COMPONENTS.Core.DraftStore", "ROLES.Workflow.Editor"})
        src = self.project / "src/demo_project"
        self.assertIn("SaveDraft", (src / "draft_store.py").read_text())
        self.assertIn("AcceptDraft", (src / "editor.py").read_text())
        self.assertNotIn("AcceptDraft", (src / "draft_store.py").read_text())

    def test_bootstrap_collision_leaves_existing_project_untouched(self):
        self.make_project()
        (self.project / "pyproject.toml").write_text("# Keep\n", encoding="utf-8")
        run = self.bootstrap()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("pyproject.toml", run.stderr)
        self.assertEqual((self.project / "pyproject.toml").read_text(), "# Keep\n")
        self.assertFalse((self.project / "scripts").exists())
        self.assertFalse((self.project / "src").exists())

    def test_generated_contracts_and_whitebox_tests_are_discoverable(self):
        self.make_project()
        run = self.bootstrap()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(json.loads(run.stdout)["modules"], ["COMPONENTS.Editor"])
        cfg = tomllib.loads((self.project / "pyproject.toml").read_text())
        patterns = cfg["tool"]["pytest"]["ini_options"].get("python_files", ["test_*.py", "*_test.py"])
        tests = self.project / "tests/e2e"
        found = {p.name for pattern in patterns for p in tests.glob(pattern)}
        self.assertIn("contracts_edit.py", found)
        self.assertIn("whitebox_editor.py", found)
        self.assertFalse((self.base / "src").exists())
        again = self.bootstrap()
        self.assertNotEqual(again.returncode, 0)
        self.assertIn("already contains files", again.stderr)


if __name__ == "__main__":
    unittest.main()
