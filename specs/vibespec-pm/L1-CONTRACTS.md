---
version: 1.0.0
---

# VibeSpec PM · Decisions and publication

## CONTRACTS.PM

- **AUTHORITY**: The PM MUST confirm a live delegation for the project, specification paths, branch and decision before approval or publication. Without it the PM MAY audit or recommend, and MUST seek the owner's decision for conflicting goals, changed scope or expanded authority.
  > Covers L0: VISION.PM_AUTHORITY
  > Verification: A request, a role name and a previous approval cannot extend or revive a delegation.

- **CLAUSES_ONLY**: The PM MUST judge a revision in a fresh review using only relevant pre-existing L0–L3 obligations at the same baseline. The requested outcome defines the question. Exclude source, tests, code examples, logs, reports, history, rationale from the applicant and external materials.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: A mixed application is returned for clean resubmission without examining engineering artifacts.

- **DECISION**: The PM MUST cite the target and supporting obligations. Reject a change contradicting an unambiguous superior requirement. Ask only for missing clauses when evidence is insufficient. Escalate conflicting goals or new authority. Approval requires a supported change within scope.
  > Covers L0: VISION.PM_HIERARCHY, VISION.PM_AUTHORITY
  > Verification: An implementation limitation cannot justify weakening a contract.

- **STRUCTURE_ONLY**: PM validation MUST check the normative L0–L3 tree without discovering or opening project source, tests, reports or archives. It MUST distinguish errors from warnings and cannot confer approval.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: Changing test anchors cannot change the PM result. Missing structural parents remain visible.

- **PUBLISH**: Only the assigned PM MAY author and apply approved wording in the delegated workflow. The PM MUST recheck authority and version, preserve unrelated edits, validate affected clauses and personally publish the exact revision. A stale base requires fresh review.
  > Covers L0: VISION.PM_INTEGRITY
  > Verification: A developer cannot implement a specification edit on the PM's behalf. Non-approvals and expired delegations leave the baseline unchanged.

- **RECEIPT**: The PM MUST reply on the original request with decision, clauses, reasons and, if published, the effective revision. Approval alone is pending. A retry MUST check the original outcome and avoid a duplicate edit.
  > Covers L0: VISION.PM_INTEGRITY
  > Verification: A lost reply cannot authorize a second publication.

- **NEW_INTENT**: The PM MUST keep owner-approved new scope and idea ingestion separate from review of an existing revision request. A request, idea, or timestamp alone cannot override an existing goal.
  > Covers L0: VISION.PM_SCOPE
  > Verification: An unapproved idea stays pending and never becomes a parent clause by implication.

## CONTRACTS.IDEAS_PIPELINE

- **BATCH_READ**: System MUST read multiple idea files in one pass.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Efficiency — prevent N round-trips.
  > Verification: `vibespec` reads all new ideas at start.

- **TIMESTAMP_ORDER**: System MUST sort ideas by filename timestamp.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Preserve user intent sequence.
  > Verification: Processing order matches chronological order.

- **LEVEL_SEEKING**: Agent MUST classify each idea to highest applicable layer.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Shift-left — prevent detail pollution.
  > Verification: Each segment has correct layer assignment.

- **DECOMPOSITION**: Agent MUST split mixed-level ideas and process sequentially.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Architectural integrity — serialize changes.
  > Verification: Higher layers approved before lower layers processed.

- **APPROVAL_REQUIRED**: The PM MUST keep an idea pending until its scope has owner approval.
  > Covers L0: VISION.PM_SCOPE
  > Verification: A saved idea alone does not change any contract.

- **COMPILE_PROMPT**: If no ideas are pending, the PM MUST limit ingestion to specification validation.
  > Covers L0: VISION.PM_SCOPE
  > Verification: No implementation or test process starts.

- **CONFLICT_DETECT**: Agent MUST identify conflicting ideas before resolution.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Analysis — detect overlapping or contradictory statements.
  > Verification: Conflict pairs logged before resolution applied.
- **CONFLICT_RES**: The PM MUST use timestamps only to order compatible clarifications and send conflicting goals to the owner.
  > Covers L0: VISION.PM_SCOPE
  > Verification: A later request cannot override a product boundary.

## CONTRACTS.REVIEW_PROTOCOL

- **SELF_AUDIT**: The PM MUST review the normative obligations of the affected layer after each revision.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: Review is traceable to existing clauses without using implementation details.

- **QUALITY_ALIGNMENT**: Agent SHOULD verify TARGET_PROJECT pillar alignment.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Maintainability, observability, determinism, modularity.
  > Verification: Warning raised for non-alignment.

- **HIERARCHY_CHECK**: Agent MUST load parent layer before editing child.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Traceability — prevent drift from parent requirements.
  > Verification: Parent layer loaded on edit start.
- **REDUNDANCY**: Agent MUST flag duplicate definitions and overlapping content.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Lean specs — avoid maintenance burden from duplicated/overlapping items.
  > Verification: Warning on redundant sections or items with overlapping scope.

- **CONSERVATION**: Rule: Information Quantity L(N) <= Information Quantity L(N+1).
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Completeness — no info loss during refinement.
  > Verification: Word count check? (Heuristic).

- **CONTRADICTION**: Agent MUST flag conflicts with existing content.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Consistency — detect axiom breakage.
  > Verification: Error on logical contradiction.

- **NOTIFICATION**: The reviewer MUST return the findings to the requester and escalate decisions outside the delegation to the owner.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: The original request receives the outcome and cited IDs.

- **SEQUENTIAL_ONLY**: The PM MUST settle each affected layer before refining the next.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: No lower-layer change precedes a decision on its parent.
- **SKILL_TRACEABILITY**: Changes to a skill workflow MUST be reflected in the owning L3 procedure.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: A shared procedure has one source across role and solo entry points.

- **ROLE_SELF_AUDIT**: Agent MUST evaluate revision quality through self-audit before fixing validation errors.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Quality-first — assess content quality before mechanical fixes.
  > Verification: Self-audit log entry recorded before validate.py execution.

- **LAYER_SPECIFIC**: Agent MUST apply layer-specific review criteria during quality review.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Precision — each layer has distinct validation focus.
  > Verification: Review checklist matches layer type (L0=Vision, L1=Contracts, L2=Arch, L3=Impl).

- **CASCADE_REVIEW**: Agent MUST evaluate downstream spec impact when reviewing current level.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Coherence — identify required updates to child-level specs.
  > Verification: Review output includes proposed reorganization for L(N+1).

## CONTRACTS.COVERAGE

- **SELF_ASSESSMENT**: The PM MUST check that L2 responsibilities and L3 obligations preserve all relevant L1 promises. The developer verifies implementation separately.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: A missing downstream obligation is reported against the affected parent.

## CONTRACTS.REJECTION_HANDLING

- **AUTOMATED_RETRY**: Agent MAY self-correct up to 3 times for fixable errors.
  > Covers L0: VISION.PM_INTEGRITY
  > Responsibility: Recovery — minimize human intervention for minor issues.
  > Verification: Max 3 retry attempts.

- **AUTOMATED_GIVEUP**: The PM MUST withdraw only the pending draft and stop after three failed retries.
  > Covers L0: VISION.PM_INTEGRITY
  > Responsibility: Safety — prevent infinite loops.
  > Verification: The previous baseline and unrelated changes survive the failed attempt and its retries.

- **HUMAN_REJECTION**: The PM MUST withdraw only the unadopted draft after rejection.
  > Covers L0: VISION.PM_INTEGRITY
  > Verification: Unrelated changes remain untouched.

- **NO_PARTIAL_COMMITS**: The PM MUST publish only complete, approved changes.
  > Covers L0: VISION.PM_INTEGRITY
  > Verification: Partial or stale work cannot become effective.

## CONTRACTS.BOOTSTRAP

- **DETECTION**: On an authorized ingestion request, the PM MUST detect missing `specs/` and start the scope inquiry.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Safety — prevent operation on uninitialized project.
  > Verification: A review or validation request cannot initialize a missing project.

- **SCOPE_INQUIRY**: The PM MUST ask the owner only for missing scope information.
  > Covers L0: VISION.PM_SCOPE
  > Verification: Known scope is reused.

- **FRONTMATTER**: Ideas and Specs MUST use YAML frontmatter for metadata.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Parsing — structured metadata.
  > Verification: Validator checks for frontmatter.

- **SCOPE_REFORM**: Agent MUST convert input to SHALL/SHALL NOT statements.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Formalization — transform vague to verifiable.
  > Verification: Output contains In-Scope and Out-of-Scope.

- **APPROVAL_GATE**: The PM MUST obtain owner approval of the initial scope before creating the project specification files.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Human gate — prevent misdirected init.
  > Verification: No project files are created during scope inquiry.

- **CERTIFICATION_OUTPUTS**: The PM MUST identify pending verification requirements during initialization and leave test setup to engineering.
  > Covers L0: VISION.PM_SCOPE
  > Verification: PM initialization creates no test files.

- **INITIALIZATION**: System MUST create L0-VISION.md and ideas/ on approval.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Structure — minimum viable spec foundation.
  > Verification: Required files exist after init.

## CONTRACTS.SPEC_MANAGEMENT

- **QUALITY_AUDITOR**: Role MUST verify all spec items follow the specified format and quality rules.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Quality — maintain high standards for spec content.
  > Verification: Violation flagged for non-compliant items.

- **CONSISTENCY_CHECKER**: Role MUST detect contradictions between different spec layers.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Integrity — ensure a unified vision across the project.
  > Verification: Conflict detected and reported.

- **PROCESS_ENFORCER**: Role MUST ensure all required workflow steps are followed.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Compliance — prevent shortcuts that bypass quality gates.
  > Verification: Error if mandatory steps are skipped.

- **SPEC_OVERSIGHT**: Role MUST audit the overall health of the specification tree.
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Strategic health — ensure project doesn't drift from L0 Vision.
  > Verification: Regular audit reports produced.

## CONTRACTS.MAINTENANCE

- **BUG_RCA**: When engineering reports a possible specification defect, the PM MUST check the affected clauses up to L0 using normative text alone.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: A developer diagnosis does not decide a specification change.

- **RECURSIVE_FIX**: Agent MUST verify proposed spec fixes against parent layers (Upward) before cascading changes (Downward).
  > Covers L0: VISION.PM_HIERARCHY
  > Responsibility: Integrity — prevent local fixes from breaking global contracts.
  > Verification: Fix proposal includes parent compliance check.

- **DELETION_JUSTIFICATION**: The PM MUST justify deletion of an obligation against the parent and escalate scope changes to the owner.
  > Covers L0: VISION.PM_HIERARCHY
  > Verification: A removed requirement has an explicit decision and rationale.

## CONTRACTS.RELOAD

- **RELOAD_TRIGGER**: The PM MUST re-read affected specification clauses after a change of baseline.
  > Covers L0: VISION.PM_INTEGRITY
  > Verification: A draft cannot be applied to a different revision on stale approval.

## CONTRACTS.TEMPLATE_GENERATION

- **USE_TEMPLATES**: Agent MUST use templates from `assets/` when generating files.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Consistency — ensure uniform formatting across all generated specs.
  > Verification: Generated files match template structure.

- **TEMPLATE_FILES**: Templates MUST include: IDEA_TEMPLATE.md, L0-VISION.md, L1-CONTRACTS.md, L2-ARCHITECTURE.md, L3-RUNTIME.md.
  > Covers L0: VISION.PM_SCOPE
  > Responsibility: Completeness — provide templates for all spec types.
  > Verification: All template files exist in `assets/`.
