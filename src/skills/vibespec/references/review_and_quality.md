# Review & Quality Reference

> **Load when**: auditing normative clauses, never engineering artifacts.

## [decision] QualityAudit

**Role**: Agent
**Trigger**: Phase 3 Self-Audit or SpecValidationWorkflow.

**Decision Rules**:

| Metric | Signal | Verdict | Action |
|--------|--------|---------|--------|
| **Information Gain** | Spec repeats parent layer without adding detail | **LOW_GAIN** | ❌ REJECT: "Mere repetition. Identify the missing obligation or flag redundancy." |
| **Terminology** | Uses "Script" or "Script-driven", or inconsistent terms | **INCONSISTENT** | ⚠️ WARN: "Standardize on Agent \| System." |
| **Expansion Ratio** | L(N) is shorter than L(N-1) | **COMPRESSION** | ⚠️ WARN: "Verify no requirements were dropped." |
| **Atomic IDs** | Item contains multiple unrelated assertions | **COMPOUND** | ❌ REJECT: "Split into atomic items." |

---

## REVIEW_PROTOCOL Checklist

When performing self-audit during refinement or review, apply these checks in order:

| Check | Description | Failure Action |
|-------|-------------|----------------|
| **ROLE_SELF_AUDIT** | Evaluate revision quality BEFORE fixing validation errors | Self-correct first |
| **HIERARCHY_CHECK** | Load L(N-1), check preservation of parent requirements | BLOCK if parent req missing |
| **TRACEABILITY** | Check explicit Covers L0 targets or a shared ID suffix | Warn on break |
| **L0_L1_COVERAGE** | Every substantive H3 item in L0 MUST be covered by at least one L1 Contract | BLOCK if L0 item lacks L1 coverage |
| **LAYER_SPECIFIC** | Apply layer-appropriate criteria (L0=Vision, L1=Contracts, L2=Architecture, L3=Runtime) | Flag misplaced content |
| **OMISSION_CHECK** | Every key in L(N-1) must be represented in L(N) | BLOCK |
| **REDUNDANCY** | Flag duplicate keys/sections across layers | Warn |
| **CONTRADICTION** | Flag conflicts with L(N-1) | BLOCK |
| **CASCADE_REVIEW** | Evaluate downstream impact, propose L(N+1) reorganization | Advise |

---

## Specification Format Rules

### Assertion / Rationale Separation

| Content Type | Format | Testable |
|-------------|--------|----------|
| Assertion | `- **ID**: Statement with MUST/SHOULD/MAY` | ✅ Yes |
| Rationale | `> Rationale: Why this matters...` | ❌ No |
| Responsibility | `> Responsibility: Who is accountable` | ❌ No (metadata) |
| Verification | `> Verification: How to check` | ✅ Defines test criteria |

**Principle**: An untestable specification = a useless specification.

### L0-VISION Format
```markdown
## In-Scope
### 1. Feature Set
- **IN**: User wants vibespec to manage specifications...

## Out-of-Scope
### 2. Exclusions
- **OUT**: User does NOT want vibespec to generate code...
```
*Note: Substantive vision requirements (e.g. `IN`, `OUT`, `VAL`) MUST ONLY be placed under H3 (`###`) headings. H2 (`##`) headings are strictly for short chapter titles. **CRITICAL: Every substantive item listed under an H3 MUST have a corresponding L1 contract that provides verification coverage for that specific vision item.** *

### L1-CONTRACTS Format
```markdown
## CONTRACTS.METADATA
- **FRONTMATTER**: System MUST validate YAML frontmatter with `version` field.
  > Responsibility: Automation — machine-parseable metadata.
  > Verification: Error on missing version.
```
*Note: Use an explicit Covers L0 reference or an ID suffix match (e.g., `CONTRACTS.SCOPE` traces to `VISION.SCOPE`).*

### L2-ARCHITECTURE Format
```markdown
## ROLES
### Roles.Agent
#### Agent
**Role**: Interprets intent, designs specifications.
- **Observes**: Existing clauses in the authorized hierarchy.
- **Decides**: Refinement strategy, layer classification.

## COMPONENTS
### Components.Core
#### Validator
**Component**: Enforces rules and quality standards.
- Input: Specs, Rules
- Output: Validation Results
```

### L3 runtime obligations

Identify each interface, decision, algorithm or workflow and its responsible L2 entity. Read only the normative descriptions, constraints and stated effects. If the obligation is expressed only in code, ask for the missing normative clause. Never interpret an example as independent authority.

### Review outcome

Trace the change upward to its justification and downward to its consequences. Report which requirements are preserved, absent, weakened or inconsistent. Distinguish a requirement's stated verification criterion from an actual result. Runtime behavior and test execution belong to engineering.
