---

## [interface] Validator

**Rationale**: Core entry point for all static architectural checks.

```code
interface Validator {
  validate(specs: ParsedSpec[]): ValidationResult
  detectGaps(specs: Spec[], tests: TestResult, src: SourceCode): GapReport
}
```

---

## [interface] QualityEngine

**Rationale**: Consolidates mechanical, semantic, and terminology rules into a single execution unit to reduce interface fragmentation.

```code
interface QualityEngine {
  checkQuality(spec: Spec): QualityResult
  execute(rules: Rule[], specs: Spec[]): Violation[]
}
```

---

## [algorithm] CoverageValidation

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

**Purpose**: Rigorous validation of specification integrity and contract compliance.

**Rationale**: High-confidence gate ensuring specs are "The Law" before implementation.

**Steps**:
1. Resolve the skill scripts independently from the target project. Load the target's specifications across all layer files. Report an empty or unrecognized input.
2. Collect every L1 contract ID before computing leaves or resolving test anchors. Group anchors identify suites. Only leaves count toward coverage.
3. Load custom rules from each L1 declaration. Treat `match_header` alternatives separated by `|` as literal labels. Report invalid YAML, missing fences or malformed rules as errors.
4. Report structural errors, traceability warnings and static coverage separately. Executing the project tests is a separate verification step.

```mermaid
graph TD
    A[Start Validation] --> B[Load: Traverse specs/]
    B --> C{Validator: Structural Checks}
    C -- Pass --> D{QualityEngine: Semantic Checks}
    C -- Fail --> E[Output: Error Summary]
    D -- Pass --> F[Output: Success Summary]
    D -- Fail --> E
```
