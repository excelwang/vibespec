# VibeSpec

VibeSpec connects product intent to observable contracts, architecture, runtime procedures and tests. The same repository contains three skills.

| Entry point | Use it for | What it can change |
| --- | --- | --- |
| [`vibespec`](src/skills/vibespec/SKILL.md) | Solo work from an idea through implementation and verification | The human approves scope and each affected specification layer. |
| [`vibespec-pm`](src/skills/vibespec-pm/SKILL.md) | Product decisions, specification review and authorized revisions | The assigned PM writes and publishes approved specifications personally, within the owner's mandate. |
| [`vibespec-dev`](src/skills/vibespec-dev/SKILL.md) | Implementation, diagnosis, testing and requests for changes | The developer can change permitted code and tests. Formal specifications remain read-only. |

A project assignment takes precedence over command names. Installing a skill grants no authority. These are collaboration rules. They do not change operating system permissions.

## Install from a checkout

Use a full Git checkout with symbolic links enabled. The Python helpers need Python 3.10+ and PyYAML. From the repository root, select the entry point for the user or bot and link it into that user's skill directory.

```sh
name=vibespec   # or vibespec-pm or vibespec-dev
mkdir -p "$HOME/.codex/skills"
ln -s "$PWD/src/skills/$name" "$HOME/.codex/skills/$name"
```

For a bot, use its workspace's `.agents/skills/` directory and install its assigned role. To export a standalone copy instead, choose a new destination and follow the repository links. A single directory of unresolved links is incomplete.

```sh
destination=$(mktemp -d)
cp -RL "src/skills/$name" "$destination/$name"
```

## Workflows

| Request | Solo | Product manager | Developer |
| --- | --- | --- | --- |
| Capture or refine owner intent | `idea`, `reflect`, `ingest` | `idea`, `reflect`, `ingest` within scope | `propose` for a specification gap |
| Audit | `review` | `review` of normative clauses | `review` of implementation against specifications |
| Validate without editing | `validate` | `validate` checks structure only | `validate` also checks static test references |
| Decide and publish | Human approval per layer | `approve` for a decision, `revise` to decide and act | Wait for the published revision |
| Diagnose and implement | `bug`, `distill`, `bootstrap impl`, `test` | Outside this role | `bug`, `distill`, `bootstrap impl`, `test` |

Prefix a command with its skill name, for example `vibespec-dev propose`. A specific request goes directly to its workflow. In solo work `vibespec` lists the commands.

### Example handoff

A draft editor promises to retain the last saved draft. L3 describes a successful save but omits failure handling.

1. The developer sends the project, baseline revision, target ID, requested behavior and relevant existing L0–L3 clauses verbatim in a fresh request. Code, test output, engineering explanations and proposed wording stay with the developer.
2. The PM checks the hierarchy. If the existing promises require retention, the PM can clarify the missing L3 branch within the delegation. A request to discard the saved draft would conflict with those promises. Conflicting goals or an expansion of authority go to the owner.
3. The PM replies with the decision, supporting IDs and the effective revision when published. The developer checks the actual revision before relying on it. Until then the old baseline governs.

## How the three skills share specifications

The [parent specification](specs/) defines shared conventions and how solo work combines the two roles. At each layer it links to the [PM specification](specs/vibespec-pm/) and [developer specification](specs/vibespec-dev/). The skill entries point to those same L1 contracts and L3 procedures through relative links under `references/`. Edit a role procedure once in its child specification. The role and solo entries both follow it.

See [technical design](docs/TECHNICAL_DESIGN.md) for the boundaries and [layer definitions](src/skills/vibespec/references/layer_system.md) for the L0–L3 format.

## Verify this repository

```sh
python3 src/skills/vibespec-pm/scripts/validate.py specs
python3 src/skills/vibespec-dev/scripts/validate.py specs
python3 -m unittest discover -s tests/specs
```

The solo checker also accepts `--specs-only`. The developer and default solo checkers count static `@verify_spec` markers on L1 leaves. Only running the tests establishes their outcomes. The repository test suite requires Python 3.11+.

## License

MIT
