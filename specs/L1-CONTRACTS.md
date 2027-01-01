---
version: 4.0.0
invariants:
  - id: INV_HUMAN_APPROVAL
    statement: "Solo refinement requires human approval for each affected layer. Delegated review follows the current project mandate."
  - id: INV_ROLE_BOUNDARY
    statement: "A skill name, workflow or proposal never grants authority."
---

# L1: VibeSpec composition and shared standards

## CONTRACTS.COMPOSITION

- **ROLE_ROUTING**: An assigned participant MUST follow only the relevant [PM contracts](vibespec-pm/L1-CONTRACTS.md) or [developer contracts](vibespec-dev/L1-CONTRACTS.md), including when addressed via the solo name.
  > Verification: A developer cannot self-approve through `vibespec`. A PM receives no engineering evidence in review.

- **REFERENCED_WORKFLOWS**: The combined skill MUST reference both role specifications and reuse their actual procedures. A change to either procedure MUST be visible through both entry points without editing a second workflow.
  > Verification: Resolve references from a fresh checkout and from each exported skill independently.

- **SOLO_AUTHORITY**: The solo operator MUST retain human approval for changes and existing command names. Solo composition MUST preserve delegated project boundaries when present.
  > Verification: Distillation stops before persistence until approved. The role workflow never inherits solo approval privileges.

## Shared conventions and solo behavior

The standards below keep existing contract IDs. Role-specific requirements live under their respective specification roots. Solo-only rules for ideas, reflection and code discovery do not authorize cross-role actions.

## CONTRACTS.L3_TYPE_ANNOTATION

- **TYPE_REQUIRED**: System MUST enforce `[Type: X]` annotation on all L3 items.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Validation — ensure routing to correct execution mechanism.
  > Verification: Zero L3 items without type annotation.

- **SCRIPT_THRESHOLD**: Agent SHOULD assign `SCRIPT` type if task is deterministic and <100 LOC.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Decision quality — balance automation vs complexity.
  > Verification: SCRIPT assigned for eligible tasks.

- **FALLBACK_RATIONALE**: Agent SHOULD document rationale for `PROMPT_FALLBACK` items.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Transparency — explain automation barriers.
  > Verification: All PROMPT_FALLBACK items have rationale.

- **PROMPT_BATCHING**: Agent SHOULD batch adjacent PROMPT_NATIVE items.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Efficiency — reduce LLM call overhead.
  > Verification: No unbatched adjacent prompts.

- **SCRIPT_NO_LLM**: Script items MUST NOT rely on LLM inference.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Cost/Determinism.
  > Verification: Input/Output must be string/struct, not prompt/completion.

- **ADAPTIVE_TYPING**: Agent MUST classify L3 items based on project topology.
  > Covers L0: VISION.L3_TYPE_ANNOTATION
  > Responsibility: Fit — adapt to Microservices (Interface), Monolith (Component), or CLI (Script).
  > Verification: Reviewer checks if type matches project architecture style.

---

## CONTRACTS.L3_QUALITY

- **INTERFACE_COMPATIBILITY**: System MUST verify type compatibility between interoperating interfaces.
  > Covers L0: VISION.L3_QUALITY
  > Responsibility: Integration — ensure producer output matches consumer input.
  > Verification: Error if output type of producer does not match input type of consumer.

## CONTRACTS.COMPILATION

- **LLM_OPTIMIZED**: System MUST produce single continuous markdown.
  > Covers L0: VISION.COMPILATION
  > Responsibility: Consumption — optimized for LLM context window.
  > Verification: Output is single file > 10KB.

- **NAVIGATION**: System MUST include TOC and preamble.
  > Covers L0: VISION.COMPILATION
  > Responsibility: Usability — enable quick jumps.
  > Verification: TOC present in output.

- **NOISE_REDUCTION**: System MUST strip frontmatter and `**Fixtures**` sections.
  > Covers L0: VISION.COMPILATION
  > Responsibility: Density — reduce token cost.
  > Verification: No YAML frontmatter in output.

## CONTRACTS.LEAF_TYPE_PURITY

- **PURE_LEAF**: System MUST enforce L2 leaf items are pure Agent OR pure Script type.
  > Covers L0: VISION.LEAF_TYPE_PURITY
  > Responsibility: Separation — no mixed responsibilities in leaf nodes.
  > Verification: Zero items with both Agent and Script keywords.

- **AGENT_KEYWORDS**: Agent indicators: 语义分析, 上下文, 判断, 推理, semantic, context, decide, infer.
  > Covers L0: VISION.LEAF_TYPE_PURITY
- **SCRIPT_KEYWORDS**: Script indicators: 遍历, 计数, 排序, 解析, scan, count, sort, parse, format.
  > Covers L0: VISION.LEAF_TYPE_PURITY

- **DECOMPOSE_MIXED**: Agent MUST decompose mixed items until each leaf is pure.
  > Covers L0: VISION.LEAF_TYPE_PURITY
  > Responsibility: Granularity — continue splitting until purity achieved.
  > Verification: All leaf items pass purity check.

## CONTRACTS.QUANTIFIED_VALIDATION

- **ATOMICITY**: System MUST enforce max 50 words per Semantic ID.
  > Responsibility: Complexity — force decomposition of complex thoughts.
  > Verification: Warning if word count > 50.

- **DEPTH**: System MUST enforce max nesting depth of 2 levels.
  > Covers L0: VISION.QUANTIFIED_VALIDATION
  > Responsibility: Structure — prevent deeply nested, hard-to-reference logic.
  > Verification: Error if depth > 2.

- **RFC2119**: System MUST enforce presence of MUST, SHOULD, or MAY in all L1 invariants and contract statements.
  > Covers L0: VISION.QUANTIFIED_VALIDATION
  > Responsibility: Precision — ensure requirements are verifiable.
  > Verification: Error if no RFC2119 keyword found in L1 item.

- **TERMINOLOGY**: System MUST enforce usage of standard terms from VISION.UBIQUITOUS_LANGUAGE.
  > Covers L0: VISION.QUANTIFIED_VALIDATION
  > Responsibility: Consistency — ensure shared vocabulary across layers.
  > Verification: Error on usage of banned or non-standard terms.

## CONTRACTS.ALGEBRAIC_VALIDATION

- **CONSERVATION**: Rule: Information Quantity L(N) <= Information Quantity L(N+1).
  > Responsibility: Completeness — no info loss during refinement.
  > Verification: Heuristic check comparing content volume between layers.

## CONTRACTS.REFLECT

- **CONTEXT_BASED**: Agent SHOULD extract ideas from current conversation.
  > Covers L0: VISION.REFLECT
  > Responsibility: Efficiency — use existing context.
  > Verification: Ideas extracted without external log access.

- **HUMAN_REVIEW**: Agent MUST get approval before saving distilled ideas.
  > Covers L0: VISION.REFLECT
  > Responsibility: Human gate — verify AI insights.
  > Verification: Approval requested before file creation.

## CONTRACTS.SCRIPT_FIRST

- **TARGET**: System MUST handle file I/O, validation, archival, formatting.
  > Covers L0: VISION.SCRIPT_FIRST
  > Responsibility: Reliability — 100% deterministic for mechanical ops.
  > Verification: Scripts used for listed operations.

- **GOAL**: System SHOULD reduce token consumption vs LLM approach.
  > Responsibility: Efficiency — free LLM for reasoning.
  > Verification: Measurable token savings.

  > Verification: Script proposal after 3+ repetitions.

- **PROACTIVE**: Agent MUST propose scripts for repetitive workflows.
  > Covers L0: VISION.SCRIPT_FIRST
  > Responsibility: Evolution — drive increasing autonomy.
  > Verification: Script proposal after 3+ repetitions.

- **DETERMINISM**: System MUST use deterministic algorithms for mechanical tasks.
  > Responsibility: Predictability — randomness is liability.
  > Verification: No stochastic behavior in scripts.

- **RATIONALE_ENFORCEMENT**: L3 interfaces and algorithms MUST include a `**Rationale**` block.
  > Covers L0: VISION.SCRIPT_FIRST
  > Responsibility: Clarity — explain the "Why" behind the logic.
  > Verification: Validator checks for presence of Rationale headers in L3.

- **INTERFACE_CONSISTENCY**: Workflow steps MUST only call methods defined in L3 interfaces.
  > Covers L0: VISION.SCRIPT_FIRST
  > Responsibility: Determinism — ensure all code-level calls are spec-governed.
  > Verification: Validator traces method calls against interface definitions.

## CONTRACTS.EVOLUTION

- **CODE_FIRST**: In solo work an owner MAY defer technical details until a design is stable. The approved hierarchy still constrains implementation.
  > Covers L0: VISION.EVOLUTION
  > Responsibility: Agility — reduce upfront friction for experimental features.
  > Verification: L1 items allowed to have no L3 children during `Pending` status.

- **DISTILLATION**: In solo work the agent MUST use `DistillWorkflow` to extract missing specs or unreasonable design choices from source code before verifying feature completion.
  > Covers L0: VISION.EVOLUTION
  > Responsibility: Accuracy — specs reflect code-discovered design decisions and omissions, not just pre-existing intent.
  > Verification: `vibespec distill` proposes concrete spec updates grounded in current code.

- **DISTILL_REVIEW**: Agent MUST route distilled spec changes through human review before persisting them.
  > Responsibility: Human gate — keep code-discovered spec changes user-approved.
  > Verification: Distilled spec updates are presented for approval before write.

## CONTRACTS.SCRIPT_USABILITY

- **HELP_MESSAGE**: System MUST implement `--help` with usage and arguments.
  > Covers L0: VISION.SCRIPT_USABILITY
  > Responsibility: Usability — agent/human discovery.
  > Verification: `python script.py --help` works.

- **AGENT_FRIENDLY_OUTPUT**: System MUST output parseable text (e.g., JSON or structured markdown).
  > Covers L0: VISION.SCRIPT_USABILITY
  > Responsibility: Integration — easy for agents to consume.
  > Verification: Output includes structured data blocks.

- **GUIDANCE_OUTPUT**: System SHOULD suggest next steps on success/failure.
  > Covers L0: VISION.SCRIPT_USABILITY
  > Responsibility: Workflow — guide the agent.
  > Verification: Output contains "Next:" or commands.

## CONTRACTS.VALIDATION

- **FULL_SCAN**: The engineering checker MUST support a comprehensive scan. The PM checker checks only specifications.
  > Covers L0: VISION.VALIDATION
  > Responsibility: Assurance — thorough check of all layers.
  > Verification: Script function `validate_project()` inspects complete tree.

- **REPORT**: System MUST summarize orphans, ratio warnings, terminology issues.
  > Covers L0: VISION.VALIDATION
  > Responsibility: Feedback — actionable maintenance report.
  > Verification: All findings listed in output object.

- **FIX_PROPOSAL**: Agents MUST report issues without persisting ideas during validation.
  > Covers L0: VISION.VALIDATION
  > Responsibility: Closing loop — convert issues to work items.
  > Verification: Idea file created for each issue when requested.

## CONTRACTS.CUSTOM_RULES

- **RULE_FILE**: System MUST collect declared rules from each L1 document in the selected specification tree.
  > Covers L0: VISION.CUSTOM_RULES
  > Responsibility: Centralization — one source of truth.
  > Verification: Rules loaded from L1.

- **RULE_SCHEMA**: System MUST validate rules against YAML schema.
  > Covers L0: VISION.CUSTOM_RULES
  > Responsibility: Stability — prevent malformed rules.
  > Verification: Error on invalid YAML.

- **VIBE_SPEC_RULES**: This project's custom rules:
  > Covers L0: VISION.CUSTOM_RULES
  ```yaml
  rules:
    - id: SCRIPT_NO_LLM
      layer: 3
      type: forbidden_terms
      match_header: "[Type: SCRIPT]"
      terms: ["prompt(", "llm.", "openai", "anthropic"]
      severity: warning

    - id: PROMPT_NO_PSEUDOCODE
      layer: 3
      type: forbidden_pattern
      match_header: "PROMPT_NATIVE|PROMPT_FALLBACK"
      pattern: "```pseudocode"
      severity: warning
  ```

## CONTRACTS.SKILL_DISTRIBUTION

- **SKILL_MD**: System MUST distribute three skill entry points in a single repository.
  > Covers L0: VISION.SKILL_DISTRIBUTION
  > Responsibility: Distribution — self-contained agent skill.
  > Verification: SKILL.md matches spec requirements.

- **COMPLIANCE**: `SKILL.md` MUST implement the "Vibespec Skill" specification.
  > Covers L0: VISION.SKILL_DISTRIBUTION
  > Responsibility: Integrity — skill matches code.
  > Verification: Audit against `specs/`.

- **ENTRY_POINT**: The solo `SKILL.md` MUST define `idea`, `reflect`, `distill` as primary triggers.
  > Covers L0: VISION.SKILL_DISTRIBUTION
  > Responsibility: Discovery.
  > Verification: Triggers present.

- **TRIGGER_WORDS**: `SKILL.md` SHOULD include conversational triggers.
  > Covers L0: VISION.SKILL_DISTRIBUTION
  > Responsibility: Natural interaction.
  > Verification: "vibe spec", "refine specs" listed.

- **PROGRESSIVE_DISCLOSURE**: `SKILL.md` SHOULD keep workflow routing concise and load detailed procedures from `references/` only when the active command requires them.
  > Covers L0: VISION.SKILL_DISTRIBUTION
  > Responsibility: Context efficiency — minimize fixed token overhead while preserving detailed guidance.
  > Verification: Major workflow details live in reference files that are directly linked from `SKILL.md`.

## CONTRACTS.METADATA

- **FRONTMATTER**: System MUST validate YAML frontmatter with `version` field.
  > Covers L0: VISION.METADATA
  > Responsibility: Automation — machine-parseable metadata.
  > Verification: Error on missing version.

---

## CONTRACTS.TRACEABILITY

- **SEMANTIC_IDS**: System MUST enforce `- **KeyName**: ...` format.
  > Covers L0: VISION.TRACEABILITY
  > Responsibility: Addressability — unique semantic keys.
  > Verification: Machine-parseable keys present.

- **NAMING_CONVENTION**: L2/L3 item names MUST follow standard programming conventions (PascalCase for Types/Roles/Components, snake_case for Functions/Scripts) and MUST NOT use ALL_CAPS.
  > Covers L0: VISION.TRACEABILITY
  > Responsibility: Readability — align spec naming with code naming.
  > Verification: Validator checks for PascalCase/snake_case and flags ALL_CAPS (except for L0/L1).

## CONTRACTS.REFLECTION

- **CONTEXT_BASED**: Agent SHOULD extract ideas from current conversation on `reflect` command.
  > Covers L0: VISION.REFLECTION
  > Responsibility: Efficiency — use existing context.
  > Verification: Ideas extracted without external log access.

- **HUMAN_REVIEW**: Agent MUST get approval before saving distilled ideas or specs.
  > Covers L0: VISION.REFLECTION
  > Responsibility: Human gate — verify AI insights.
  > Verification: Approval requested before file creation.

- **CODE_TO_SPEC**: In solo work `DistillWorkflow` MUST treat Source Code as evidence for missing or unreasonable design during engineering discovery, then present suggestions for human review.
  > Covers L0: VISION.REFLECTION
  > Responsibility: Code establishes observed behavior only. It cannot authorize a change or become evidence for PM review.
  > Verification: Distill output identifies the code evidence and the proposed spec correction before persisting changes.

## CONTRACTS.STRICT_TESTABILITY

- **MOCK_GENERATION**: Agent MUST generate mock objects for external interfaces.
  > Covers L0: VISION.STRICT_TESTABILITY
  > Responsibility: Isolation — unit tests must not depend on environment.
  > Verification: Mocks used in generated tests.

- **WORKFLOW_INTEROP_COVERAGE**: L3 workflow specs MUST cover interface interoperability.
  > Covers L0: VISION.STRICT_TESTABILITY
  > Responsibility: Integration — verify communication between components.
  > Verification: Workflow tests exercise cross-interface data flow.

- **STRICT_TESTABILITY_DEF**: Items with MUST/SHOULD/MAY are considered testable requirements.
  > Covers L0: VISION.STRICT_TESTABILITY
- **RATIONALE_SEPARATION**: Use `> Rationale:` block for explanations to avoid mixing logic with commentary.
  > Covers L0: VISION.STRICT_TESTABILITY
- **RFC2119_ENFORCEMENT**: System MUST require RFC2119 keyword in L1 items.
  > Covers L0: VISION.STRICT_TESTABILITY

## CONTRACTS.TERMINOLOGY_ENFORCEMENT

> Covers L0: VISION.UBIQUITOUS_LANGUAGE

```yaml
standard_terms:
  Validate: Static checks (linting, structure)
  Verify: Dynamic checks (runtime tests)
  Pipeline: Linear sequence
  Flow: Branching logic
  Assert: Hard-blocking failure
  Error: Runtime exception
  Violation: Spec non-compliance
```
