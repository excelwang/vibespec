---
version: 1.0.0
---

# VibeSpec Dev · Engineering and handoff

## CONTRACTS.DEV

- **READ_ONLY**: The developer MUST preserve formal specs at all four layers including nested specification trees. No creation, edits, moves, deletion, delegated signing or commits of specifications. Receiving an approval does not transfer writing authority.
  > Covers L0: VISION.DEV_BASELINE
  > Verification: Diagnosis, implementation and verification leave every normative file unchanged.

- **DIAGNOSE**: The developer MUST compare observed behavior against the contract, trace disagreements from implementation up through L3, L2, L1 and L0, and fix implementation when the requirement is sound. Review-only requests stop at findings.
  > Covers L0: VISION.DEV_BASELINE
  > Verification: A failing test does not trigger a specification rewrite or a weaker acceptance check.

- **PROPOSE**: For a possible specification gap the developer MUST separate engineering evidence from the PM request. Only the project, baseline, affected IDs, requested outcome and exact relevant normative clauses may cross. No implementation, logs, test results, attachments or proposed replacement text.
  > Covers L0: VISION.DEV_HANDOFF
  > Verification: The recipient can evaluate the request without consulting any engineering record.

- **RESUME**: The developer MUST confirm the PM's published revision and affected clauses before relying on changed behavior. On rejection, uncertainty or an unpublished decision the prior specification remains in force.
  > Covers L0: VISION.DEV_HANDOFF
  > Verification: An approval message without a revision never changes the working baseline.

- **SCAFFOLD**: The developer MUST start an implementation scaffold only on explicit request using valid specifications. Refuse existing or conflicting work before writing. Generate the minimal implementation and tests separately from execution.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Verification: A collision leaves all original files and specifications intact.

- **EVIDENCE**: The developer MUST keep static anchor coverage, black-box contract outcomes and supplemental test results distinct. Test source belongs to engineering even when named `tests/specs/`. Follow the project's test permissions and preserve assertion intent.
  > Covers L0: VISION.DEV_VERIFICATION
  > Verification: Coverage alone never establishes a pass. Restricted tests remain untouched.

## CONTRACTS.GAP_ANALYSIS

- **GAP_DETECTION**: The developer MUST report missing links from specification to implementation during engineering review.
  > Covers L0: VISION.DEV_BASELINE
  > Verification: A gap is reported without editing the specification.

- **GAP_CATEGORIES**: System MUST classify gaps as MISSING, OUTDATED, or ORPHAN.
  > Covers L0: VISION.DEV_BASELINE
  > Responsibility: Clarity — different gap types require different actions.
  > Verification: Report includes categorized gap list.

## CONTRACTS.PROJECT_PLATFORM_COMPLIANCE

> These contracts define the standards enforced by Vibespec on the target project's code and test artifacts.

- **TRACEABILITY_TAGGING**: Target project tests MUST include `@verify_spec("ID")` annotations.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Coverage — enable automated coverage calculation.

- **COMPLIANCE_ENFORCEMENT**: Testing of the target project MUST verify all `MUST` constraints as defined in L1.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Fidelity.

---

- **L1_WORKFLOW_COVERAGE**: The developer MUST check that deterministic requirements have realistic workflow scenarios.
  > Covers L0: VISION.DEV_VERIFICATION
  > Verification: Engineering review identifies missing or unverified scenarios separately from static anchors.

## CONTRACTS.BUILD_STRATEGY

- **GAP_ANALYSIS_FIRST**: Agent MUST perform gap analysis during self-audit before implementation.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Responsibility: Risk reduction — understand current state before changes.
  > Verification: Gap assessment included in build/audit output.

- **INCREMENTAL_REFACTOR**: Agent SHOULD prefer incremental changes over full rewrites.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Responsibility: Stability — minimize disruption to working code.
  > Verification: Changes preserve git history continuity.

- **REWRITE_THRESHOLD**: Agent MUST request human approval if gap exceeds 70%.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Responsibility: Human oversight — large changes require confirmation.
  > Verification: notify_user called when gap > 70%.

## CONTRACTS.TESTING_WORKFLOW

- **UNCOVERED_LIST**: System MUST list L1 contract sections with 0 test coverage.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Transparency — make gaps visible.
  > Verification: `validate.py` output includes "Missing Impl" list.

- **SRC_PRECONDITION**: Agent MUST NOT generate tests when `src/` is empty. Test generation requires existing implementation code.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Pragmatism — no empty shells without code to test.
  > Verification: `vibespec test` skips generation if `src/` is empty or missing.

- **SINGLE_PASS_GENERATION**: Agent MUST generate tests in a single pass. For each L1 `## CONTRACTS.*` section:
  > Covers L0: VISION.DEV_VERIFICATION
  1. If `src/` has corresponding implementation → generate **complete test** with real assertions and `src/` imports.
  2. If `src/` lacks corresponding implementation → generate **skip-marked test** with `self.skipTest("Pending src/ implementation")`.
  Both cases include: `@verify_spec("CONTRACTS.XXX")` annotation, docstring quoting L1 contract, and `# ASSERTION INTENT:` comment block.
  > Responsibility: Completeness — dashboard shows passing + skipped counts from day one.
  > Verification: All L1 sections have test files; filled tests import from `src/`; unfilled tests have `skipTest`.

- **INTENT_LOCK**: Agent MUST NOT modify docstrings or `ASSERTION INTENT` blocks when updating a previously skipped test.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Integrity — prevent weakening of pass conditions.
  > Verification: Diff shows changes only in test body, not in docstrings or intent comments.

- **QUALITY_GUARD**: System MUST reject test bodies containing tautological assertions (e.g., `assertTrue(True)`, bare `pass`).
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Quality — prevent meaningless tests.
  > Verification: Lint script checks for real `self.assert*` calls and `src/` imports.

- **HUMAN_APPROVAL_TEST**: The developer MUST present original L1, assertion intent and generated tests for human review before publishing generated tests.
  > Covers L0: VISION.DEV_VERIFICATION
  > Verification: Review stays with engineering and the owner. No test material is sent to a PM for specification approval.

- **TEST_GRANULARITY**: Tests MUST be organized at L1 H2 (`## CONTRACTS.*`) level granularity.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Maintainability — one test file per H2 section.
  > Naming: `test_contracts_<suffix_snake_case>.py`.
  > Verification: Each test file maps to exactly one `## CONTRACTS.*` section.

- **EXECUTION_REPORT**: System MUST report PASS/FAIL/SKIP counts.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Transparency — summarize test results.
  > Verification: Report distinguishes filled vs skipped tests.

## CONTRACTS.CERTIFICATION

- **ERROR_PRONE_FOCUS**: Agent MUST design tests targeting error-prone usage patterns.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Quality — cover realistic failure scenarios users encounter.
  > Verification: Tests include edge cases and common misuse patterns.

- **REALISTIC_CONTEXT**: Agent MUST use realistic Context/Expectation content matching actual project inputs.
  > Covers L0: VISION.DEV_VERIFICATION
  > Responsibility: Relevance — test scenarios must reflect real user/script inputs, not placeholders.
  > Verification: Tests contain concrete, project-specific examples.

## CONTRACTS.WORKFLOW_EXECUTION

- **UNATTENDED_EXECUTION**: The developer SHOULD batch authorized deterministic engineering work.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Verification: Batching never includes an edit to specifications.

- **BUILD_BEFORE_TEST**: System MUST execute validation and audits before manual test execution.
  > Covers L0: VISION.DEV_IMPLEMENTATION
  > Responsibility: Correctness — verify against latest artifacts.
  > Verification: Workflow sequence is Refine → Validate & Audit → Test.
