---
version: 4.0.0
---

# VibeSpec · Composition

## ROLES

### Roles.Solo

- Observes the owner's request, project rules and any role assignment.
- Decides which procedure applies. The [specification owner](vibespec-pm/L2-ARCHITECTURE.md) owns decisions and the [developer](vibespec-dev/L2-ARCHITECTURE.md) owns engineering. A person working alone can use both procedures with human approval.
- Acts through the selected procedure. Within a delegated team, the assigned role stays fixed across requests, command aliases and retries. The application transport belongs to the host team.
- Covers `CONTRACTS.COMPOSITION`, `REFLECT`, `REFLECTION` and `EVOLUTION`.

## COMPONENTS

### Components.Core

#### Validator

- Input is a selected specification tree. The shared structural checks operate solely on its normative Markdown.
- Output is the structural report. The engineering extension may inspect a separately selected test tree and report static coverage.
- Covers `VALIDATION`, `TRACEABILITY`, `CUSTOM_RULES`, `METADATA` and the shared quality conventions.

### Components.System

#### ProjectManager

- Input is a selected project, the requested skill and the project assignment.
- Output identifies project data paths and the installed templates and tools appropriate to the role. The host remains responsible for authorizing changes.

#### System

- Input is a skill invocation with project and role context.
- Output is the selected procedure from the two child specifications plus any solo-only approval step. The router owns no independent copies of role workflows.
- Covers `CONTRACTS.COMPOSITION` and `SKILL_DISTRIBUTION`.
