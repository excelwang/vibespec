---
version: 1.0.0
---

# VibeSpec PM · Responsibilities

### Roles.SpecOwner

- Observes the user's scope of delegation and a revision request containing a baseline, requested outcome and existing clauses. For initial authoring, separately observes scope explicitly supplied or approved by the owner.
- Decides whether the proposed change is permitted by the hierarchy. A request cannot grant its own authority or supply evidence of product intent.
- Acts by returning a finding, asking for missing clauses, escalating a decision or personally publishing the minimum justified change. No implementation, test or deployment work.
- Covers `CONTRACTS.PM`, `IDEAS_PIPELINE`, `BOOTSTRAP`, `REVIEW_PROTOCOL`, `COVERAGE`, `SPEC_MANAGEMENT`, `MAINTENANCE`, `REJECTION_HANDLING`, `RELOAD` and `TEMPLATE_GENERATION`.

### Components.SpecCheck

- Input is the normative L0–L3 Markdown in the selected specification tree.
- Output identifies structural errors and traceability warnings. There is no source, test discovery, behavior certification or approval channel.
- Covers `CONTRACTS.PM.STRUCTURE_ONLY`. The spec owner decides semantic consistency and verifies the revision themselves.
