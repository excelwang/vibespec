---
version: 4.0.0
---

# Solo composition

## [decision] Agent

Implements: [Role: ROLES.Solo]

| Request | Procedure | Boundary |
|---|---|---|
| Assigned PM | [PM decisions](../vibespec-pm/L3-RUNTIME/review.md) or [owner intent](../vibespec-pm/L3-RUNTIME/authoring.md) | No engineering evidence in revision review |
| Assigned developer | [Engineering review](../vibespec-dev/L3-RUNTIME/diagnosis.md) or [implementation](../vibespec-dev/L3-RUNTIME/implementation.md) | No specification writes |
| Solo | Compose the relevant procedures below | The owner retains human approval |

## [workflow] ReflectWorkflow

Implements: [Role: ROLES.Solo]

**Steps**

1. Use [CaptureIdea, BootstrapWorkflow or IdeaToSpecWorkflow](../vibespec-pm/L3-RUNTIME/authoring.md) for `idea`, `reflect` or `ingest`. Preserve the distinction between saving a candidate and adopting it.
2. In solo use, seek human approval for scope and each affected layer before descending. For a new project retain the existing empty `tests/specs/` preparation after approval in solo mode.
3. For an engineering gap use [the developer's diagnosis](../vibespec-dev/L3-RUNTIME/diagnosis.md). No automatic certification.

## [workflow] SoloDistillation

Implements: [Role: ROLES.Solo]

**Steps**

1. Extract missing specs or unreasonable design from code through [DistillWorkflow or BugRCAWorkflow](../vibespec-dev/L3-RUNTIME/diagnosis.md). Keep the engineering findings separate. For `bug review` stop after diagnosis and recommended fixes.
2. **Human Approval** — in solo use `notify_user(DraftSpecs)` means present the observed discrepancy, uncertainty and proposed change to the human. Do not persist ideas or specifications before confirmation.
3. After approval use [specification review and publication](../vibespec-pm/L3-RUNTIME/review.md) one affected layer at a time. A delegated developer ends at a clean handoff, never at publication. A delegated PM evaluates only the existing clauses in a fresh conversation.

## [workflow] AuditWorkflow

Implements: [Role: ROLES.Solo]

**Steps**

1. For `review` use [SpecAuditWorkflow](../vibespec-pm/L3-RUNTIME/review.md). Report findings before any requested repair.
2. If the owner also asks for implementation review, run [ImplementationReview](../vibespec-dev/L3-RUNTIME/diagnosis.md) separately. No engineering evidence enters a delegated revision decision.
