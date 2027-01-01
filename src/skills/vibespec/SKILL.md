---
name: vibespec
description: Use VibeSpec ("vibe spec", "vibe-spec", "refine specs") for the combined solo L0–L3 workflow. Routes intent and specification work to the PM procedures and implementation and verification to developer procedures. Assigned teams keep their role boundaries.
---

# VibeSpec

This is the solo entry point. It composes the [PM sub-specification](references/vibespec-pm/L1-CONTRACTS.md) and [developer sub-specification](references/vibespec-dev/L1-CONTRACTS.md). Follow the linked procedure for the requested operation. Use the target project for data and this skill's directory for tools.

**Resolve the assignment first.** In a delegated project use only the assigned role, even if the user invokes the combined name. A developer may propose a change but cannot edit formal specifications. A PM may decide and personally publish within scope using only existing L0–L3 clauses in a fresh review. Keep code, tests, logs and engineering explanations out of that review. Escalate conflicting goals or expansion of authority to the owner. No skill invocation grants permission. Skip any operation outside the assignment. An assigned developer uses [ProposeRevision](references/vibespec-dev/L3-RUNTIME/diagnosis.md) for specification changes. An assigned PM never opens an engineering procedure for review.

## Choose the requested workflow

- `vibespec` — List the applicable commands. Go directly to a specifically requested workflow.
- `vibespec idea <content>`, `vibespec reflect`, `vibespec ingest` — [PM authoring](references/vibespec-pm/L3-RUNTIME/authoring.md) with the [solo ingestion rules](references/ingest_workflows.md) and [templates](assets/). Confirm reflected ideas before saving.
- `vibespec review [SPEC_ID]` — [PM specification audit](references/vibespec-pm/L3-RUNTIME/review.md) using the [layer system](references/layer_system.md) and [quality checklist](references/review_and_quality.md). For an assigned developer, review implementation against the specification instead.
- `vibespec validate` — Read-only, without ingestion. Follow [validation and approval rules](references/review_workflows.md). Use only the structural command for a PM.
- `vibespec bug [description]` and `vibespec distill` — [Developer diagnosis](references/vibespec-dev/L3-RUNTIME/diagnosis.md). For `bug review` stop at findings. In solo use, extract missing or unreasonable design details from code and propose spec improvements for human review. Follow [the solo approval boundary](references/review_workflows.md) before writing ideas or specs. In delegated work stop at the clean proposal.
- `vibespec bootstrap impl` and `vibespec test` — [Developer implementation and certification](references/vibespec-dev/L3-RUNTIME/implementation.md) with the [testing protocol](references/testing_protocol.md). Bootstrap requires an explicit request. Verification remains separate.

For solo refinement, validate the draft and seek human approval for each affected layer before proceeding. Preserve unapproved ideas and unrelated edits. See [concepts](references/CONCEPTS.md) for a short introduction.

## Tools

Resolve `SKILL_DIR` from this file, including through symlinks, and `PROJECT` to the absolute target root. The Python tools require PyYAML. Default solo validation includes static test discovery. A relative `--tests-dir` starts at the project root.

```sh
python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"
```

For structural checks only, use `python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs" --specs-only`. Report structural errors, traceability warnings and static coverage separately. Markers never establish that tests passed.

For explicit implementation bootstrap after validation, select `py`, `js`, `ts`, `go`, `rs` or `cs` and use `python3 "$SKILL_DIR/scripts/bootstrap_impl.py" --repo-root "$PROJECT" --lang "$PROFILE"`.
