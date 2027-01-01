---
version: 4.0.0
---

## [interface] Validator

Implements: [Component: COMPONENTS.Core.Validator]

**Rationale**: Core entry point for all static architectural checks.

```code
interface Validator {
  validate(specs: ParsedSpec[]): ValidationResult
  auditCoverage(specs: ParsedSpec[], tests: TestAnnotations[]): CoverageReport
}
```

---

## [interface] QualityEngine

Implements: [Component: COMPONENTS.Core.Validator]

**Rationale**: Consolidates mechanical, semantic, and terminology rules into a single execution unit to reduce interface fragmentation.

```code
interface QualityEngine {
  checkQuality(spec: Spec): QualityResult
  execute(rules: Rule[], specs: Spec[]): Violation[]
}
```

---

## [algorithm] CoverageValidation

Implements: [Component: COMPONENTS.Core.Validator]

**Rationale**: Enforces Lawson's Law — every requirement must have a downstream or represent a leaf action.

```pseudocode
function validate_coverage(specs: Spec[]) -> Violation[]:
  violations = []
  graph = build_ref_graph(specs)
  
  for item in graph.upstream_items():
    if len(graph.get_downstream(item.id)) == 0:
      violations.append(OrphanViolation(item.id))
  
  return violations
```

---

## [workflow] SpecValidationWorkflow

Implements: [Component: COMPONENTS.Core.Validator]

**Steps**

1. Apply [StructureCheck](../vibespec-pm/L3-RUNTIME/review.md) to the selected specification tree. Load declared L1 rules across files and diagnose invalid declarations.
2. For engineering and default solo validation only, add [static test traceability](../vibespec-dev/L3-RUNTIME/diagnosis.md). Resolve groups against the union of contract IDs and count leaves only.
3. Separate findings from actual project test results. A structure-only invocation never discovers tests or prints a test coverage verdict.
