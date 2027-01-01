# Solo review and approval

For a specification audit or validation, use [SpecAuditWorkflow and StructureCheck](vibespec-pm/L3-RUNTIME/review.md). The default solo validator also performs the static engineering audit in [ImplementationReview](vibespec-dev/L3-RUNTIME/diagnosis.md). Leave the project untouched. For an assigned PM, use only the structural checker and normative clauses.

For a bug or code-discovered gap use [BugRCAWorkflow or DistillWorkflow](vibespec-dev/L3-RUNTIME/diagnosis.md). In solo use present engineering evidence, the closest spec IDs, the gap and uncertainty to the **human**. A human may request a draft, validate it in a separate copy, then explicitly approve its adoption. Only the approved wording goes through [layered refinement](vibespec-pm/L3-RUNTIME/authoring.md). An observed behavior is never itself a requirement.

In a delegated project stop after the developer's proposal. Only a clean specification request may enter a new PM review. The same operator must not switch roles to approve their own discovery.
