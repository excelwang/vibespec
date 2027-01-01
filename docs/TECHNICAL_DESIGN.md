# VibeSpec technical design

## One specification per responsibility

VibeSpec uses its own four layers. The root owns shared conventions, command routing and solo approval. Each child owns the decisions, inputs and procedures of one role.

| Layer | Root | Product manager | Developer |
| --- | --- | --- | --- |
| L0 | [Shared goals](../specs/L0-VISION.md) | [Decision authority](../specs/vibespec-pm/L0-VISION.md) | [Implementation goals](../specs/vibespec-dev/L0-VISION.md) |
| L1 | [Composition and shared conventions](../specs/L1-CONTRACTS.md) | [Review and publication](../specs/vibespec-pm/L1-CONTRACTS.md) | [Engineering obligations](../specs/vibespec-dev/L1-CONTRACTS.md) |
| L2 | [Routing and validation](../specs/L2-ARCHITECTURE.md) | [Specification ownership](../specs/vibespec-pm/L2-ARCHITECTURE.md) | [Implementation and test responsibilities](../specs/vibespec-dev/L2-ARCHITECTURE.md) |
| L3 | [Solo composition](../specs/L3-RUNTIME/03-automation.md) | [Owner intent](../specs/vibespec-pm/L3-RUNTIME/authoring.md) and [decisions](../specs/vibespec-pm/L3-RUNTIME/review.md) | [Diagnosis and requests](../specs/vibespec-dev/L3-RUNTIME/diagnosis.md) and [implementation](../specs/vibespec-dev/L3-RUNTIME/implementation.md) |

The agent follows the selected Markdown procedure directly. The role and solo skills use relative links to the same child specification in this checkout. There is no second workflow to synchronize and no requirement to install the other role. A standalone export follows the links when copied and must be refreshed to pick up later changes.

The former single role `ROLES.Agent.Agent` now maps to `ROLES.Solo` for command selection, `ROLES.SpecOwner` for product decisions and `ROLES.Developer` for engineering. The existing L2 component IDs, L1 contract IDs and L3 workflow names remain available across the three trees.

## Decision boundaries

In solo work the human approves scope and each affected layer. In a team the assignment selects one role before command routing. The project defines who may approve, which paths are covered and how a change takes effect.

A developer may discover a discrepancy in code, including during `bug` or `distill`. If the specification settles it, correct the implementation. If a decision is needed, prepare a fresh request with only the project, revision, targeted clauses, requested outcome and exact existing obligations. The developer retains engineering evidence separately.

The PM evaluates the existing hierarchy in a fresh context. Mixed submissions go back for clean input. The PM requests missing clauses, rejects incompatibilities with superior obligations and refers conflicting goals or expanded authority to the owner. A delegated revision is drafted and published by the PM. A decision alone leaves the current baseline in effect. A concurrent change to the relevant baseline requires renewed review.

The host handles conversations, identity, version control and the project mandate. The skills do not install permission checks, background tasks or deployment hooks.

## Validation and implementation

Layer and document IDs come from names such as `L1-CONTRACTS.md` or a containing `L3-RUNTIME/` directory. Headings and named obligations export IDs. The version belongs in YAML frontmatter. The structural helper collects definitions before checking duplicate IDs, L0–L1 coverage, L3 form and declared validation rules.

- [PM validation](../src/skills/vibespec-pm/scripts/validate.py) uses only the structural helper. It skips engineering and archive directories. It has no test discovery options.
- [Developer validation](../src/skills/vibespec-dev/scripts/validate.py) and the [solo checker](../src/skills/vibespec/scripts/validate.py) extend the same structure checks with a static test audit. `--specs-only` skips that audit. `tests/specs/` contains engineering material.
- [Implementation bootstrap](../src/skills/vibespec-dev/scripts/bootstrap_impl.py) uses the same structural parser and the developer templates. An explicit request selects the language. Existing implementation files, supported tests or conflicting destinations stop normal generation. Bootstrap does not run tests.
- [Certification](../src/skills/vibespec/references/testing_protocol.md) checks public L1 behavior and keeps supplemental tests separate. Preserve original contract text and assertion intent. A group marker organizes tests, a leaf marker supplies traceability and an executed assertion supplies evidence. Report failures and skips explicitly.

The [role skill tests](../tests/specs/test_role_skills.py) export each entry point to a temporary directory, resolve its links, observe the PM helper's file access and run the engineering helpers against disposable specifications.
