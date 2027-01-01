---
version: 1.0.0
---

# VibeSpec Dev · Responsibilities

### Roles.Developer

- Observes the approved specification baseline, implementation and available engineering evidence.
- Decides whether to fix implementation, report a gap or request clarification. The developer has no authority to grant a specification change.
- Acts on implementation and permitted tests. Sends a specification-only request through the project's existing channel and verifies the returned revision before relying on it.
- Covers `CONTRACTS.DEV`, `GAP_ANALYSIS` and `BUILD_STRATEGY`.

### Components.ImplementationBootstrap

- Input is a validated L1–L3 design, an explicit request and a supported language profile.
- Output is the minimal source, tests and runner. Existing source or conflicting destinations stop generation.
- Covers `CONTRACTS.DEV.SCAFFOLD`.

### Components.Workflow

#### TestEngine

- Input is approved L1 behavior, public interfaces and, for separate supplemental checks, implementation internals.
- Output separates static coverage, skips, actual passes and failures. Verification cannot authorize a change to a requirement.
- Covers `CONTRACTS.TESTING_WORKFLOW`, `PROJECT_PLATFORM_COMPLIANCE`, `CERTIFICATION` and `WORKFLOW_EXECUTION`.
