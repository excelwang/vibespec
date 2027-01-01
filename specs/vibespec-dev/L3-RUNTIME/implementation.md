---
version: 1.0.0
---

# Implementation and verification

## [workflow] ImplementationBootstrapWorkflow

Implements: [Component: COMPONENTS.ImplementationBootstrap]

**Steps**

1. Require an explicit `bootstrap impl` request, an existing design with valid L1, L2 and L3, and no existing source or supported test files. Stop on structural errors or a conflicting destination. Report missing or ambiguous specifications to the owner.
2. Read the approved design and select the requested language profile. Ask only if it is unspecified. Plan one black-box contract suite per L1 section and one source module per L2 role or component leaf. Associate L3 items by the component or role named in each `Implements` declaration. Respect domain and leaf spelling.
3. Use the installed bootstrap helper and its templates. Generate minimal `src/`, black-box skeletons, separate supplemental skeletons, discovery settings and `scripts/test-workflow.sh`. Leave the normative tree unchanged. Never use scaffolding to overwrite an implementation.
4. Report the created files. Do not run project tests during bootstrap. Certification remains a separate request.

## [workflow] CertificationWorkflow

Implements: [Component: COMPONENTS.Workflow.TestEngine]

**Steps**

1. Only on a verification request, confirm that `src/` contains implementation. If missing, report the prerequisite and offer explicit implementation bootstrap. Do not bootstrap or invent passing test bodies.
2. Read the testing protocol and original L1 contracts. Work only on permitted test paths. Preserve existing assertion intent and immutable docstrings. Where test edits are restricted, report proposed coverage without changing those files.
3. Exercise public behavior with black-box assertions, one suite for each L1 section. Keep white-box checks separate. Use skipped skeletons with traceable anchors for unfinished contracts. Preserve unimplemented obligations.
4. Present L1 text, assertion intent and generated test code for any required engineering or human review. Keep this material out of PM revision requests. Validate static annotations and run the authorized native test command after approval.
5. Report passed, failed and skipped counts separately from static coverage. Give missing prerequisites and unresolved discrepancies. A failing test never authorizes the developer to change formal specifications.

## [interface] TestEngine

Implements: [Component: COMPONENTS.Workflow.TestEngine]

**Rationale**: Provides a safe, isolated environment for verifying contract compliance via automated test execution.

```code
interface TestEngine {
  generate(contracts: Contract[]): TestCode[]
  execute(tests: Path, env: 'MOCK' | 'REAL'): ExecutionResult
}
```

---

## [algorithm] GenerationAlgorithm

Implements: [Component: COMPONENTS.ImplementationBootstrap]

**Rationale**: Transforms verified specifications into actionable implementation certifications.

```pseudocode
for each L1 contract section:
    plan one black-box test file with a skeleton marker for each leaf
for each L2 implementation module:
    plan a separate supplemental test file
check all destination paths before creating any file
write source, tests/e2e, language-specific discovery settings and scripts/test-workflow.sh
```
