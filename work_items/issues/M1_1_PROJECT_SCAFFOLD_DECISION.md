# [DESIGN] M1.1 Project Scaffold Decision

## Issue Type

`DESIGN`

## Labels

- `area:cli`
- `area:config`
- `area:policy`
- `phase:M1-safety-core`
- `risk:medium`
- `status:ready`

## Goal

Decide the initial Python project scaffold for `db-migration-agent` before implementation begins.

The decision should define the minimum structure needed for M1 Safety Core while keeping database access, model calls, scanner logic, converter logic, and sandbox apply out of scope.

## Context

M0 established the project operating system. M1 starts the safety core.

Before writing implementation code, the project needs a small design decision for:

- Python package layout.
- CLI entrypoint approach.
- Test framework.
- Config/policy parsing approach.
- Lint/format strategy.
- Where safety core modules should live.
- What must remain unimplemented until later milestones.

## Scope

- Choose Python packaging style.
- Choose test framework.
- Choose config parsing approach.
- Choose CLI framework or no-framework approach.
- Define initial source tree layout.
- Define initial test tree layout.
- Define naming conventions for safety core modules.
- Define explicit M1 implementation boundaries.

## Out Of Scope

- Application code implementation.
- Database connection code.
- SQL Server scanner.
- PostgreSQL sandbox apply.
- PostgreSQL style learning connector.
- Model API integration.
- Converter implementation.
- Migration run execution.
- Production deployment.

## Safety Constraints

- Does this touch a database? `no`
- Does this call a model? `no`
- Can this expose credentials? `no`, if the design keeps credentials as env references only.
- Can this write to a database? `no`

Required refusal behavior to preserve in later implementation:

- Refuse raw credentials in config.
- Refuse production apply.
- Refuse non-sandbox apply.
- Refuse model-bound payloads that contain detected secrets.

## Design Questions

1. Should the package use `src/db_migration_agent/` layout?
2. Should CLI use `argparse`, `click`, or `typer`?
3. Should config validation use dataclasses, pydantic, or plain typed dict/schema checks?
4. Should tests use `pytest`?
5. What modules are allowed in M1?
6. What modules are explicitly deferred?
7. What file should own operation authorization rules?
8. What file should own redaction utilities?

## Recommended Starting Point

Initial recommendation for the architect to evaluate:

```text
pyproject.toml
src/db_migration_agent/
  __init__.py
  cli/
    __init__.py
  config/
    __init__.py
  policy/
    __init__.py
  redaction/
    __init__.py
  logging/
    __init__.py
tests/
  unit/
```

This is only a design candidate. The design output should justify the final choice.

## Deliverables

- A design doc under `docs/architecture/` or `docs/vibecode/`.
- A recommended project tree.
- Chosen Python tooling.
- Explicit deferred modules/features.
- Follow-up implementation issue contracts for M1.2 and M1.3.

## Acceptance Criteria

- [ ] The design chooses a Python package layout.
- [ ] The design chooses CLI approach.
- [ ] The design chooses test framework.
- [ ] The design chooses config/policy validation approach.
- [ ] The design states which modules may be implemented in M1.
- [ ] The design states which modules must not be implemented yet.
- [ ] The design preserves sandbox-only and no-secret policies.
- [ ] The design creates follow-up issue contracts for config/policy schema and operation authorization.

## Verification Plan

Manual review:

- Confirm the design does not introduce DB access.
- Confirm the design does not introduce model access.
- Confirm the design references `docs/00_SOURCE_OF_TRUTH.md`.
- Confirm follow-up issues are small enough for implementation.

No code tests are required for this design-only issue.

## Next Prompt

You are Migration Tool Architect Agent for db-migration-agent.

Task:
Create the M1.1 project scaffold design decision.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/13_CLI_COMMAND_DESIGN.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/08_DEFINITION_OF_DONE.md
- work_items/M1_SAFETY_CORE.md
- work_items/issues/M1_1_PROJECT_SCAFFOLD_DECISION.md

Constraints:
- Do not implement application code.
- Do not create DB connector code.
- Do not call any model API.
- Do not add sandbox apply.
- Do not hardcode credentials.
- Keep the design small enough to unlock M1 Safety Core only.

Deliverables:
- Design decision document.
- Recommended initial project tree.
- Follow-up issue contract for M1.2 Config And Policy Schema.
- Follow-up issue contract for M1.3 Operation Authorization.

Stop when:
- The design is reviewable and no implementation code has been added.

