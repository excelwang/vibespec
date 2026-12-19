# Review Workflows Reference

> **Load when**: `vibespec review`, `vibespec bug`, `vibespec distill`, or validation-only audit work.

## SpecAuditWorkflow

Load `references/layer_system.md` and `references/review_and_quality.md`.

**Steps**:
1. Confirm that the target item belongs in its current layer.
2. Load the item, its parent, and its direct children.
3. Compare the item against its parent for missing or weakened requirements.
4. Check the item for terminology, atomicity, rationale, and testability problems.
5. Compare the item against its children for downstream drift or forbidden logic.
6. Report violations, malformed content, and drift before editing.

## DistillWorkflow

1. Load [the layer system](layer_system.md) and read the relevant scope, specs, code and tests.
2. For each discrepancy, identify the observed behavior with a path and symbol, the closest spec ID, the consequence and the highest affected layer.
3. Distinguish an implementation defect from missing or outdated intent. Propose a code fix for a defect. For a specification gap show the proposed change, supporting evidence and remaining uncertainty.
4. Validate a proposed spec draft in an isolated copy. Present it for approval before writing any ideas or specs to the project. Apply approved changes by layer and validate the result.

## BugRCAWorkflow

### Phase 1: Trace
1. Compare code against L3.
2. If code matches, compare L3 against L2.
3. If L3 matches, compare L2 against L1.
4. If L2 matches, compare L1 against L0.
5. Identify the highest incorrect layer as the root cause.

### Phase 2: Resolve
1. For review-only requests, stop with evidence and a proposal. Otherwise follow the project approval process. If the specs are correct, fix the implementation and preserve the specs. For a spec defect start at the highest incorrect item.
2. Cascade the correction downward through lower layers and code.
3. Revalidate and certify the repaired path.

## SpecValidationWorkflow

Load `references/review_and_quality.md`.

**Trigger**: No pending ideas, self-hosting validation, or validation-only review work.

**Steps**:
1. Run `python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"`.
2. Apply the QualityAudit and REVIEW_PROTOCOL checks.
3. Summarize structural errors, warnings, and traceability gaps.
4. If issues exist, propose concrete follow-up fixes or ideas.
5. Report what was checked. Leave execution of project tests to the requested verification workflow.
