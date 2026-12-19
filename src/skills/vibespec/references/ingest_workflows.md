# Ingest Workflows Reference

> **Load when**: `vibespec ingest`, `vibespec bootstrap impl`, `vibespec test`, first-time bootstrap, or idea refinement work.

## BootstrapWorkflow

**Trigger**: `specs/` does not exist.

**Steps**:
1. Use the supplied project description. Ask only for missing scope information.
2. Reformulate it into declarative scope statements:
   - split into in-scope and out-of-scope
   - use unambiguous, machine-verifiable language
3. Present the reformulated scope for approval and stop.
4. After approval, use `assets/L0-VISION.md` for structure. Keep only the approved project content in `specs/L0-VISION.md`. Template examples do not define requirements.
5. Create `ideas/` and an empty `tests/specs/` if absent. Preserve any existing files in both directories.
6. Run `python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"`.

At the L0-only stage, substantive items may lack L1 coverage. Report those gaps as pending contract work. Keep the requirements intact and obtain approval for the next layer before filling them in.

## ImplementationBootstrapWorkflow

**Trigger**: Explicit `vibespec bootstrap impl`.

**Use when**: `specs/` already exists, but `src/` and supported test files do not.

**Steps**:
1. Run `python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"` and stop on structural errors.
2. Read `L1`, `L2`, and `L3` in full before deciding the initial implementation surface.
3. Derive the minimal implementation map:
   - one black-box contract test file per `L1` `## CONTRACTS.*` section
   - one implementation module per leaf `L2` `ROLES.*` or `COMPONENTS.*` item
   - related `L3` items attached as source comments or stubs. In an L3 section use `Implements: [Component: COMPONENTS.Core.Editor]` for an L2 `### Components.Core` / `#### Editor` pair. Use `[Role: ROLES.Domain.Name]` for a role. Namespace capitalization is normalized. Domain and leaf spelling must match.
4. Confirm the target language profile with the user if it is not already explicit.
5. Run `python3 "$SKILL_DIR/scripts/bootstrap_impl.py" --repo-root "$PROJECT" --lang "$PROFILE"`.
6. Generate:
   - minimal `src/` skeleton
   - black-box contract test skeletons
   - white-box supplemental test skeletons
   - `scripts/test-workflow.sh`
7. Do not run project-native tests in this workflow.
8. After bootstrap, direct the user to `vibespec test` when they are ready to refine or certify verification.

## IdeaToSpecWorkflow

### Phase 1: Ingest
1. List only direct `ideas/*.md` files in filename timestamp order. Exclude `ideas/archived/`.
2. If none exist, halt and report that no pending ideas remain.

### Phase 2: Consolidated Analysis And Decomposition

Load `references/layer_system.md`.

1. Read all pending idea files in one batch.
2. Read `specs/L0-VISION.md`. Identify out-of-scope ideas separately and keep unresolved files intact.
3. Detect conflicts and resolve by latest timestamp.
4. Synthesize the in-scope batch into one logical change set.
5. Determine the highest affected layer.
6. For L0 generation, keep substantive vision content under H3 headings and maintain direct L0 -> L1 coverage.
7. Decompose mixed-layer changes into ordered segments from highest layer to lowest.

### Phase 3: Layered Refinement Cycle

Load `references/review_and_quality.md`.

1. Design the changes for the current layer.
2. Draft the edits for that layer only.
3. Run `python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"`.
4. If validation fails fewer than three times, self-audit and retry.
5. If validation keeps failing, undo only the current draft and report the remaining errors.
6. Run the REVIEW_PROTOCOL checklist.
7. Present the validated draft to the user and stop for approval.
8. After approval, move to the next lower layer only if needed.

### Phase 4: Archive And Complete

1. Move approved, processed ideas to `ideas/archived/`. Never overwrite an existing archive or move pending files.
2. Perform gap analysis across L1 -> L2 -> L3 -> Code.
3. When no pending ideas remain, offer certification. Start it only when requested.

## CertificationWorkflow

Load `references/testing_protocol.md`.

**Trigger**: Manual approval or `vibespec test`.

**Precondition**: `src/` must be non-empty.

**Steps**:
1. If `src/` is missing or empty, stop and direct the user to `vibespec bootstrap impl`.
2. Keep `L1` contract tests black-box only and keep white-box coverage in separate files.
3. For each L1 `## CONTRACTS.*` section, generate or refine one black-box test file.
4. Exercise implemented behavior through the public API.
5. For an individual unimplemented contract, keep its test marked as a skipped skeleton.
6. Present L1 text, assertion intent, and generated code for review.
7. After approval, run the project-native test command.
8. Report PASS, FAIL, and SKIP counts.

## Script-First Optimization

1. If a mechanical step is repeated, capture it as a new script idea.
2. Move stable logic from prompt text into `scripts/`.
3. Reuse scripts before writing fresh manual procedures.
