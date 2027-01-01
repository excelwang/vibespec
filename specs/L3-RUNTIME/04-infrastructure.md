---
version: 4.0.0
---

# Implementation and verification

## [interface] ProjectManager

Implements: [Component: COMPONENTS.System.ProjectManager]

**Rationale**: Handles physical project structure and external resource integration.

```code
interface ProjectManager {
  init(name: string): Project
  build(artifacts: ArtifactSet): BuildOutput
}
```

## [workflow] SoloImplementation

Implements: [Role: ROLES.Solo]

**Steps**

1. Route an explicit implementation bootstrap to [ImplementationBootstrapWorkflow](../vibespec-dev/L3-RUNTIME/implementation.md). Keep the existing public bootstrap command and profiles.
2. Route a verification request to [CertificationWorkflow](../vibespec-dev/L3-RUNTIME/implementation.md). Bootstrap and certification remain separately requested actions. Report actual test outcomes separately from marker coverage.
