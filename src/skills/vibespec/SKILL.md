---
name: vibespec
description: Use for VibeSpec ("vibe spec", "vibe-spec", "refine specs") and projects using traceable L0–L3 specifications. Capture ideas, validate or review specs, distill changes from code, bootstrap an implementation from specs, and check contract tests.
---

# VibeSpec

Keep the user's intent traceable from vision through contracts, architecture, runtime and tests. Use the current project for data and the installed skill for its tools.

## Locate the project and tools

Resolve `SKILL_DIR` to the directory containing this SKILL.md, even through a symlink. Set `PROJECT` to the absolute target repository root. Resolve `ideas/`, `specs/`, `src/` and `tests/` under `PROJECT`. Use this skill's [templates](assets/) and scripts. The Python tools require PyYAML.

For validation, including after spec edits, run the following from any working directory.

```bash
python3 "$SKILL_DIR/scripts/validate.py" "$PROJECT/specs"
```

A relative `--tests-dir` is resolved from the project root. Report structural errors, traceability warnings and static coverage separately. Test markers alone cannot establish that tests passed.

## Choose the requested workflow

- **`vibespec`** — List these workflows. A specific request goes directly to its workflow.
- **`vibespec idea <content>`** — Save the supplied idea using [the idea template](assets/IDEA_TEMPLATE.md) and a timestamped name under `ideas/`. Preserve existing files and leave ingestion for a separate request.
- **`vibespec reflect`** — Propose ideas drawn from the current conversation. Obtain approval before saving them.
- **`vibespec ingest`** — Use [ingest workflows](references/ingest_workflows.md). Missing specs trigger BootstrapWorkflow. Otherwise process direct pending `ideas/*.md` files in IdeaToSpecWorkflow, excluding archives. With no pending ideas, use SpecValidationWorkflow.
- **`vibespec validate`** — Run SpecValidationWorkflow in [review workflows](references/review_workflows.md) without editing or ingesting.
- **`vibespec review [SPEC_ID]`** — Run SpecAuditWorkflow for the given item or layer, applying [review and quality](references/review_and_quality.md). Report findings before any requested repair.
- **`vibespec bug [description]`** — Trace the failure with BugRCAWorkflow in [review workflows](references/review_workflows.md). For `vibespec bug review` stop after diagnosis and proposed fixes.
- **`vibespec distill`** — Use DistillWorkflow in [review workflows](references/review_workflows.md) to extract missing or unreasonable design details from code and propose spec improvements for human review. Show evidence and obtain approval before persisting proposed changes.
- **`vibespec bootstrap impl`** — Only for an explicit implementation bootstrap in a specs-only repository. Follow ImplementationBootstrapWorkflow in [ingest workflows](references/ingest_workflows.md) and the [testing protocol](references/testing_protocol.md). The script accepts `py`, `js`, `ts`, `go`, `rs` or `cs`. With a validated project and selected profile, run `python3 "$SKILL_DIR/scripts/bootstrap_impl.py" --repo-root "$PROJECT" --lang "$PROFILE"`. Preserve existing work on conflicts.
- **`vibespec test`** — Use CertificationWorkflow in [ingest workflows](references/ingest_workflows.md) and the [testing protocol](references/testing_protocol.md). If implementation is missing, report the prerequisite and point to the explicit bootstrap workflow. Keep black-box contracts separate from supplemental tests.

## When refining a specification

Read [the layer system](references/layer_system.md) before classifying or auditing layers. Check the current L0 scope and revisit relevant parent and child items when context changes. Preserve L0 → L1 → L2 → L3 traceability and the project's layer approval process. Validate drafts before proposing them for adoption. Preserve unrelated edits when revising or rolling back a draft. See [concepts](references/CONCEPTS.md) for a short introduction.
