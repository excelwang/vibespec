---
name: vibespec-dev
description: Implement and verify approved VibeSpec requirements as a developer (开发、排查、契约测试、规格提案). Use for implementation review, bug diagnosis, code discovery, scaffolding, testing or a clean request to the PM. Formal specifications are read-only.
---

# VibeSpec Dev

Follow the [developer contract](references/vibespec-dev/L1-CONTRACTS.md). Read the approved L0–L3 baseline, including relevant nested specifications. **Never write, move, delete, stage or commit formal specs**, even after approval or under a different command name. Do not create an idea or draft patch to bypass the PM. Fix implementation to match valid requirements. Only the PM authors the specification change.

For an assigned developer, a request using the short name `vibespec` stays within this skill. Route a specification change to `propose` even when the requester says it has already been approved. Do not switch to PM or solo authoring.

## Choose the operation

- `vibespec-dev review [ID]` — [ImplementationReview](references/vibespec-dev/L3-RUNTIME/diagnosis.md) compares promised behavior with actual paths, including failure and recovery. Report findings first.
- `vibespec-dev bug [description]` — [BugRCAWorkflow](references/vibespec-dev/L3-RUNTIME/diagnosis.md) traces implementation → L3 → L2 → L1 → L0. Fix authorized code defects. For `bug review` stop at diagnosis and a recommendation.
- `vibespec-dev distill` — [DistillWorkflow](references/vibespec-dev/L3-RUNTIME/diagnosis.md) discovers possible omissions. Keep source locations, evidence and uncertainty in the engineering report.
- `vibespec-dev propose` — Use [ProposeRevision and its request format](references/vibespec-dev/L3-RUNTIME/diagnosis.md). Provide only project, baseline, clause IDs, intent and relevant existing normative text. Exclude source, code blocks, test results, logs, implementation rationale and suggested replacement text. Use a fresh PM conversation when authorized. Verify the published revision before relying on a change.
- `vibespec-dev validate` — Validate structure and static L1 test traceability. Do not edit or execute project tests.
- `vibespec-dev bootstrap impl` or `vibespec-dev test` — Follow [implementation and certification](references/vibespec-dev/L3-RUNTIME/implementation.md) and the [testing protocol](references/testing_protocol.md). Write only permitted implementation and test paths. Protect assertion intent.

## Tools

Resolve `SKILL_DIR` from this file and `PROJECT` to the target repository. Use the [layer definitions](references/layer_system.md) for classification. Python helpers require PyYAML.

```sh
python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"
```

A relative `--tests-dir` starts at the project root. Report structural errors, traceability warnings, marker coverage and actual test outcomes separately. Only on explicit bootstrap, after validation, choose `py`, `js`, `ts`, `go`, `rs` or `cs` and run the helper.

```sh
python3 "$SKILL_DIR/scripts/bootstrap_impl.py" --repo-root "$PROJECT" --lang "$PROFILE"
```

Bootstrap preserves existing work and does not run the tests. Certification is a separate action.
