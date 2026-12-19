## [interface] TestEngine

**Rationale**: Provides a safe, isolated environment for verifying contract compliance via automated test execution.

```code
interface TestEngine {
  generate(contracts: Contract[]): TestCode[]
  execute(tests: Path, env: 'MOCK' | 'REAL'): ExecutionResult
}
```

---

## [algorithm] GenerationAlgorithm

**Rationale**: Transforms verified specifications into actionable implementation certifications.

```pseudocode
for each L1 contract section:
    plan one black-box test file with a skeleton marker for each leaf
for each L2 implementation module:
    plan a separate supplemental test file
check all destination paths before creating any file
write source, tests/e2e, language-specific discovery settings and scripts/test-workflow.sh
```

---

## [workflow] ImplementationBootstrapWorkflow

**Rationale** — Generate a testable starting point without overwriting a working implementation.

**Steps**
1. Resolve the target repository and validate its L1, L2 and L3 inputs. Refuse existing source files or supported tests.
2. Select the requested language profile and generate the file plan. A conflicting destination stops generation before the first write.
3. Report created files. Leave project test execution to certification.

---

## [interface] ProjectManager

**Rationale**: Handles physical project structure and external resource integration.

```code
interface ProjectManager {
  init(name: string): Project
  build(artifacts: ArtifactSet): BuildOutput
}
```

---

## [workflow] CertificationWorkflow

**Purpose**: Verify system correctness by generating, refining, and executing L1 contract tests.

**Rationale**: Consolidates the verification lifecycle into a single pipeline to ensure L1 compliance.

**Steps**:
1. **Manual Initiation**: `Agent.propose("Certification")` -> **Human Approval Gate**.
2. `TestEngine.generate(specs)` → StubArtifacts
    - *Constraint*: Only L1 items (Contracts) SHALL generate automated tests.
3. [Loop] **Refinement**: 
    - [Role] `Agent.analyze(StubArtifacts)` → ImplementationProposals
    - **Human Approval**: `notify_user(ImplementationProposals)`
    - `System.writeCode(ImplementationProposals)` → ExecutableTests
4. Validate the revised specs and test annotations.
5. Run the approved project-native test command.
6. Report passing, failed and skipped tests separately, including any missing prerequisites.
