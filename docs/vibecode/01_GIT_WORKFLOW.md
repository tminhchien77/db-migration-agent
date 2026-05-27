# Git Workflow

## Repository State

The local folder may begin before Git is initialized. Once Git is initialized, this workflow applies.

Recommended setup:

```text
git init
git branch -M main
```

Do not commit secrets or local environment files.

## Branch Model

Use small branches:

```text
main
work/<issue-id>-<short-name>
docs/<issue-id>-<short-name>
policy/<issue-id>-<short-name>
spike/<issue-id>-<short-name>
```

Branch meaning:

| Prefix | Use |
| --- | --- |
| `work/` | Implementation task. |
| `docs/` | Documentation or planning task. |
| `policy/` | Security, safety, config policy, or guardrail task. |
| `spike/` | Time-boxed exploration that may not be merged. |

## Main Branch Rules

`main` should contain only reviewed work.

No direct commits to `main` after GitHub collaboration begins.

Before merge:

- PR links an issue.
- Scope matches issue.
- Safety checklist is complete.
- Verification is recorded.
- Reviewer concerns are resolved or explicitly deferred.

## Commit Style

Use concise conventional-style prefixes:

```text
docs: add M0 operating system
policy: add sandbox apply contract
cli: scaffold dry-run command
test: add secret redaction cases
prompt: add table conversion template
scanner: add metadata inventory reader
validation: add static SQL guard
report: add migration summary artifact
```

## Commit Boundaries

Good commits:

- One concept.
- Reviewable diff.
- No unrelated formatting churn.
- No generated clutter unless required.

Avoid:

- Mixing docs, runtime code, and broad refactors.
- Committing local connection files.
- Hiding policy changes inside feature commits.

## Protected Files

Changes to these paths require extra care:

```text
docs/00_SOURCE_OF_TRUTH.md
docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
docs/12_HUMAN_APPROVAL_POLICY.md
configs/migration_policy.yaml
configs/agent_policy.yaml
```

PRs touching these files should be labeled:

```text
area:security
risk:high
status:needs-review
```

## Files That Must Stay Local

Do not commit:

```text
.env
.env.*
connections.yaml
*.local.yaml
secrets/
migration_runs/
```

Future implementation should add `.gitignore` before runtime artifacts exist.

## Spike Rules

Spikes are allowed for exploration, but:

- Use `spike/` branch.
- Time-box the work.
- Do not merge raw spike code.
- Convert findings into a design issue or implementation task.
- Delete unsafe experiments.

