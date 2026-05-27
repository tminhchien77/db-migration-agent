# [TASK] M1.2 Config And Policy Schema

## Issue Type

`TASK`

## Labels

- `area:config`
- `area:policy`
- `phase:M1-safety-core`
- `risk:medium`
- `status:ready`

## Goal

Implement config and policy schema loading for M1 Safety Core without connecting to any database.

The implementation should parse existing YAML examples, validate allowed shapes, and reject unsafe or unknown fields.

## Scope

- Create initial Python project scaffold based on `docs/architecture/0001_PROJECT_SCAFFOLD_DECISION.md`.
- Add `pyproject.toml`.
- Add package skeleton under `src/db_migration_agent/`.
- Add config loader and Pydantic models for:
  - `configs/connections.example.yaml`
  - `configs/migration_policy.yaml`
  - `configs/agent_policy.yaml`
- Reject unknown fields in safety-relevant models.
- Reject raw secret fields such as `password` or `connection_string`.
- Validate connection engines and roles.
- Add unit tests for valid and invalid config examples.

## Out Of Scope

- Real database connection testing.
- CLI command implementation beyond minimal testable plumbing if needed.
- SQL Server scanner.
- PostgreSQL scanner.
- Model API integration.
- Operation authorization implementation beyond schema fields.
- Redaction utility implementation.
- Sandbox apply.
- Converter logic.

## Safety Constraints

- Does this touch a database? `no`
- Does this call a model? `no`
- Can this expose credentials? `yes`, if raw secret fields are accidentally accepted; therefore they must be rejected.
- Can this write to a database? `no`

Required refusal behavior:

- Reject `password`.
- Reject `connection_string`.
- Reject `dsn` when it contains credentials.
- Reject unknown connection `role`.
- Reject unknown connection `engine`.
- Reject profiles that mix incompatible role/engine combinations.

## Deliverables

- `pyproject.toml`
- `src/db_migration_agent/config/`
- `src/db_migration_agent/core/errors.py`
- Unit tests under `tests/unit/config/`
- Minimal documentation note if schema behavior needs clarification.

## Acceptance Criteria

- [ ] Existing `configs/connections.example.yaml` parses successfully.
- [ ] Existing `configs/migration_policy.yaml` parses successfully.
- [ ] Existing `configs/agent_policy.yaml` parses successfully.
- [ ] A config containing raw `password` fails.
- [ ] A config containing raw `connection_string` fails.
- [ ] Unknown engine fails.
- [ ] Unknown role fails.
- [ ] Unknown safety-relevant fields fail.
- [ ] No database connector code is added.
- [ ] No model API code is added.

## Verification Plan

Run unit tests:

```text
pytest tests/unit/config
```

Manual file check:

```text
find src -maxdepth 4 -type f | sort
```

Expected:

- Only config/core package files needed for this task.
- No `db/`, `scanner/`, `model/`, `converter/`, or `apply/` package.

## Dependencies

- M1.1 Project Scaffold Decision.

## Next Prompt

You are Safety Core Implementation Agent for db-migration-agent.

Task:
Implement M1.2 Config And Policy Schema only.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/architecture/0001_PROJECT_SCAFFOLD_DECISION.md
- configs/connections.example.yaml
- configs/migration_policy.yaml
- configs/agent_policy.yaml
- work_items/issues/M1_2_CONFIG_AND_POLICY_SCHEMA.md

Constraints:
- Do not connect to any database.
- Do not implement scanner.
- Do not implement converter.
- Do not implement model runtime.
- Do not implement sandbox apply.
- Do not hardcode credentials.
- Reject raw secret fields.

Deliverables:
- Python scaffold required for config loading.
- Config/policy Pydantic models.
- Loader functions.
- Unit tests for valid examples and unsafe configs.

Stop when:
- Config tests pass.
- No database or model runtime code exists.

