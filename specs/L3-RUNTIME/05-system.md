---
version: 4.0.0
---

## [interface] System

Implements: [Component: COMPONENTS.System.System]

**Rationale**: The central command router that orchestrates high-level project-wide actions and initializations.

```code
interface System {
  route(input: string): Command
  dispatch(command: Command): Workflow
}
```

## [decision] ProjectStart

Implements: [Role: ROLES.Solo]

- Missing specifications and an ingestion request use [the PM bootstrap](../vibespec-pm/L3-RUNTIME/authoring.md) with owner-approved scope.
- Existing specifications and an explicit implementation bootstrap use [the developer bootstrap](../vibespec-dev/L3-RUNTIME/implementation.md).
- A validation request never starts either bootstrap.
