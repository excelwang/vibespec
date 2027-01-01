---
version: 1.0.0
---

# Engineering review and handoff

## [workflow] ImplementationReview

Implements: [Role: ROLES.Developer]

**Steps**

1. Establish the exact project, branch, revision and applicable specification roots, including nested products. Read the relevant L0–L3 requirements. Preserve their content, names, locations and permissions across all engineering work.
2. For `review` compare actual public behavior to the promised outcome. Examine real code paths, validation order, policy enforcement, idempotency and recovery. Helper names and passing markers do not prove behavior.
3. For `validate` use the engineering checker to inspect structural integrity, traceability and test annotations. Report the chosen test tree, errors, warnings and missing or skipped coverage separately. Do not run tests, edit or ingest during validation.
4. Keep evidence, paths, observations and reproduction steps in the engineering report. Identify missing, outdated or orphan links. Findings alone never change the baseline.

## [workflow] BugRCAWorkflow

Implements: [Role: ROLES.Developer]

**Steps**

1. Reproduce the symptom where authorized. Compare implementation to L3, then L3 to L2, L2 to L1 and L1 to L0. Identify the first unsupported assumption and the highest affected requirement.
2. If the specification is sound, fix the implementation and exercise the public contract. When only diagnosis was requested (`bug review`), stop at evidence and recommendations.
3. If existing obligations conflict or leave a consequential gap, use the proposal workflow. Do not revise formal specifications, acceptance criteria or test intent to fit observed behavior. Continue unrelated work against the existing baseline.

## [workflow] DistillWorkflow

Implements: [Role: ROLES.Developer]

**Steps**

1. Examine relevant scope, code, tests and specifications. For each mismatch keep the observed behavior, path, symbol, impact, closest spec ID and uncertainty in an engineering-only report.
2. Distinguish implementation defects from gaps in the documented intent. Propose a code fix for a defect. For a gap, state the desired observable outcome separately. No specification, draft patch or pending idea is written by this workflow.
3. Offer the clean request below. An authorized delivery can use the existing team channel. Never send the engineering report as the request.

## [workflow] ProposeRevision

Implements: [Role: ROLES.Developer]

**Steps**

1. Check whether existing clauses already settle the question. If they do, follow them for current work. If the owner explicitly asks to change that behavior, prepare a separate request for the stated change only. Do not silently extend it to changing a parent goal. For either a gap or a requested change, use only the fields below, quoting normative text exactly. Include the target, its ancestors and any peers or children needed to check consistency.
2. Exclude source, code examples, implementation arguments, logs, test code or results, historical discussions, links to external evidence, attachments and proposed replacement wording. Never mislabel an engineering observation as a requirement. Missing clauses remain unresolved.
3. Keep the request local unless sending is authorized. Use one fresh PM conversation through the project's existing channel. Check the original thread before retrying. No additional service, vote or shared engineering conversation is required.
4. On a request for clauses supply only the missing existing text. On rejection, escalation, delay or approval without publication, use the original specification. On publication, verify the actual version and cited clauses before implementing and testing. The PM personally authors and commits changes, even after approval.

### Request format

| Field | Content |
|---|---|
| Project and baseline | Authorized project and exact revision |
| Target and intent | Clause ID and the change in observable behavior being requested |
| Existing constraints | IDs and verbatim relevant L0–L3 normative text from that revision |

The conversation identifies the request. Reuse its ID for a follow-up. Do not add an engineering justification field.
