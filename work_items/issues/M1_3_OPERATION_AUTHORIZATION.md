# [SECURITY] M1.3 Operation Authorization

## Issue Type

`SECURITY`

## Labels

- `area:policy`
- `area:security`
- `phase:M1-safety-core`
- `risk:high`
- `status:ready`

## Goal

Implement centralized operation authorization so future CLI commands cannot decide database-sensitive behavior inline.

Authorization must answer whether a requested operation is allowed for a given connection profile under the loaded migration policy.

## Scope

- Add operation definitions in `src/db_migration_agent/policy/operations.py`.
- Add authorization logic in `src/db_migration_agent/policy/authorization.py`.
- Add policy models if not already completed in M1.2.
- Add explicit refusal errors for unsafe operations.
- Add unit tests for allowed and denied operation/profile combinations.

## Out Of Scope

- Real database connections.
- `connection test` against a real DB.
- SQL Server scanner.
- PostgreSQL style learning connector.
- Sandbox apply execution.
- CLI implementation beyond minimal test hooks if needed.
- Model API integration.
- Redaction implementation.
- Converter logic.

## Safety Constraints

- Does this touch a database? `no`
- Does this call a model? `no`
- Can this expose credentials? `no`, if tests use only synthetic profiles.
- Can this write to a database? `no`

Required refusal behavior:

- Refuse `sandbox_apply` unless profile engine is `postgresql` and role is `sandbox`.
- Refuse `production_write` for every current profile.
- Refuse `data_row_scan` for every current profile.
- Refuse `metadata_scan` on PostgreSQL sandbox profiles.
- Refuse `style_learning` on SQL Server source profiles.
- Refuse unknown operations.
- Refuse unknown roles.

## Required Authorization Matrix

| Operation | SQL Server Source | PostgreSQL Sandbox | PostgreSQL Sample/Dev |
| --- | --- | --- | --- |
| `connection_test` | allow | allow | allow |
| `metadata_scan` | allow | deny | deny |
| `object_definition_scan` | allow | deny | deny |
| `style_learning` | deny | deny | allow |
| `sandbox_apply` | deny | allow | deny |
| `validation` | deny | allow | deny |
| `data_row_scan` | deny | deny | deny |
| `production_write` | deny | deny | deny |

## Deliverables

- `src/db_migration_agent/policy/operations.py`
- `src/db_migration_agent/policy/authorization.py`
- Authorization-related models or errors as needed.
- Unit tests under `tests/unit/policy/`.

## Acceptance Criteria

- [ ] Authorization matrix is implemented.
- [ ] `sandbox_apply` is allowed only for PostgreSQL sandbox.
- [ ] `production_write` is denied for all profiles.
- [ ] `data_row_scan` is denied for all profiles.
- [ ] Unknown operations are denied.
- [ ] Denied operations return or raise a clear policy violation.
- [ ] Tests cover every operation in the matrix.
- [ ] No database connector code is added.
- [ ] No model API code is added.

## Verification Plan

Run policy tests:

```text
pytest tests/unit/policy
```

Manual file check:

```text
find src/db_migration_agent -maxdepth 3 -type f | sort
```

Expected:

- Policy/config/core files only.
- No scanner, converter, model, DB, or apply runtime.

## Dependencies

- M1.1 Project Scaffold Decision.
- M1.2 Config And Policy Schema.

## Next Prompt

You are Safety Core Implementation Agent for db-migration-agent.

Task:
Implement M1.3 Operation Authorization only.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/12_HUMAN_APPROVAL_POLICY.md
- docs/architecture/0001_PROJECT_SCAFFOLD_DECISION.md
- configs/migration_policy.yaml
- configs/agent_policy.yaml
- work_items/issues/M1_3_OPERATION_AUTHORIZATION.md

Constraints:
- Do not connect to any database.
- Do not implement `connection test` against a real DB.
- Do not implement scanner.
- Do not implement converter.
- Do not implement sandbox apply execution.
- Do not call a model API.
- Deny unknown operations by default.

Deliverables:
- Operation enum or constants.
- Central authorization function/service.
- Policy violation error path.
- Unit tests for full authorization matrix.

Stop when:
- Authorization tests pass.
- Non-sandbox apply is denied by test.
- No database or model runtime code exists.

