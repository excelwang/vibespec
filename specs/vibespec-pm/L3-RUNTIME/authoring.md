---
version: 1.0.0
---

# Owner intent and specification authoring

These operations capture new owner intent. They do not provide evidence for a pending revision decision.

## [workflow] CaptureIdea

Implements: [Role: ROLES.SpecOwner]

**Steps**

1. For `idea` record only supplied owner intent in the idea template. For `reflect` propose candidates privately from an owner conversation and obtain approval before saving. Skip engineering discussions and other agents' proposals.
2. Write a new timestamped `ideas/YYYY-MM-DDTHHMM-short-description.md` without overwriting an existing file. Keep ingestion separate. A recorded idea is pending until adopted.

## [workflow] BootstrapWorkflow

Implements: [Role: ROLES.SpecOwner]

**Steps**

1. Only when `ingest` targets a project missing specifications, obtain missing scope from the owner. State observable in-scope and out-of-scope goals. Request approval before initialization.
2. After approval, create `ideas/` if needed and author only the approved L0 content using the vision template. Preserve existing files. Leave implementation and test setup to engineering.
3. Run the structure check and report uncovered L0 goals as pending L1 work. Do not erase requirements to clear a finding.

## [workflow] IdeaToSpecWorkflow

Implements: [Role: ROLES.SpecOwner]

**Steps**

1. For an existing tree list direct pending `ideas/*.md` in timestamp order, excluding archives. If none are pending, run only the specification audit and structural check. Do not initialize or certify an implementation.
2. Use owner-confirmed scope. Keep unconfirmed or out-of-scope material pending. Later clarifications can supersede earlier wording only within the same approved intent. Report genuine conflicts to the owner. Never turn the latest timestamp into product authority.
3. Consolidate related changes and use `LayerClassification` to identify the highest affected layer. For existing delegated revision requests use the separate review workflow and existing clauses alone.
4. Draft one layer, check parent coverage and affected children, then validate. Apply `RetryLogic` to failures. An owner approves new goals and solo changes. A delegated PM may decide routine revisions within the existing mandate.
5. Use the publication workflow for adopted changes. Archive only approved, fully processed ideas under `ideas/archived/` without overwriting files. Report remaining specification gaps. Leave implementation gaps and verification to the developer.

## [decision] LayerClassification

Implements: [Role: ROLES.SpecOwner]

- Record owner goals and boundaries in L0.
- Put observable obligations and measurable acceptance criteria in L1.
- Assign roles, components and responsibilities in L2.
- Describe operational workflows, decisions and interfaces in L3.

Split mixed items before refinement. Ask about unresolved intent instead of guessing.

## [decision] RetryLogic

Implements: [Role: ROLES.SpecOwner]

- For a correctable draft error, retry validation after a focused repair, up to three times.
- For a rejected draft, an unresolved error or a failed tool, withdraw only your own pending edits. Report the reason and preserve the existing baseline.
- If the baseline changes, review the relevant clauses again before editing.
