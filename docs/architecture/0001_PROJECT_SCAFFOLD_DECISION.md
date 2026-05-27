# ADR 0001: Project Scaffold Decision

## Status

Accepted for M1 Safety Core.

## Date

2026-05-27

## Context

`db-migration-agent` is a local CLI AI-assisted migration workbench for SQL developers.

The project must grow carefully because database migration tooling can create high-impact failures if scope, security, and runtime boundaries are unclear.

M1 Safety Core must establish config, policy, redaction, refusal behavior, and test foundations before any real database connector, scanner, model runtime, converter, or sandbox apply path exists.

This decision defines the initial Python scaffold that future implementation agents should follow.

Authoritative constraints come from:

- `docs/00_SOURCE_OF_TRUTH.md`
- `docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md`
- `docs/12_HUMAN_APPROVAL_POLICY.md`
- `docs/13_CLI_COMMAND_DESIGN.md`
- `work_items/M1_SAFETY_CORE.md`

## Decision Summary

Use a Python `src/` package layout with a thin Typer-based CLI shell, Pydantic-based config/policy validation, pytest for tests, Ruff for lint/format, and explicit safety modules for policy authorization and redaction.

M1 implementation must remain non-database and non-model. It may create package scaffolding and safety-core modules only.

## Chosen Tooling

| Concern | Decision | Reason |
| --- | --- | --- |
| Language | Python 3.11+ | Stable modern typing support without requiring the newest runtime. |
| Package layout | `src/db_migration_agent/` | Prevents accidental imports from repository root and scales cleanly. |
| Package metadata | `pyproject.toml` | Standard Python project configuration. |
| CLI framework | Typer | Good nested command ergonomics for long-lived CLI; command handlers must stay thin. |
| Config format | YAML files loaded with safe parsing | Existing config examples are YAML and readable for local operators. |
| Config validation | Pydantic models with forbidden extra fields | Strong validation, clear errors, and safer handling of unknown keys. |
| Tests | pytest | Common, simple, good for negative safety cases. |
| Lint/format | Ruff | Fast single tool for linting and formatting. |
| Type checks | mypy after initial scaffold | Useful once safety-core module interfaces exist. |

## Initial Project Tree

Future M1 implementation should create this tree:

```text
pyproject.toml
src/
  db_migration_agent/
    __init__.py
    cli/
      __init__.py
      app.py
      commands/
        __init__.py
    config/
      __init__.py
      loader.py
      models.py
      validation.py
    policy/
      __init__.py
      operations.py
      authorization.py
      models.py
    redaction/
      __init__.py
      detector.py
      models.py
    audit/
      __init__.py
      events.py
      policy_checks.py
    core/
      __init__.py
      errors.py
      result.py
tests/
  unit/
    config/
    policy/
    redaction/
    audit/
```

## Naming Decisions

Use `audit/` instead of `logging/`.

Reason:

- `logging` can be confused with Python's standard library module.
- The project needs audit-friendly events, policy checks, and later migration-run evidence, not generic application logging only.

Use `core/errors.py` for shared refusal/error types.

Recommended error types:

- `DbMigrationAgentError`
- `ConfigValidationError`
- `PolicyViolationError`
- `UnsafeOperationError`
- `RedactionViolationError`

Use `policy/operations.py` as the canonical list of operation names.

Recommended operation names:

- `connection_test`
- `metadata_scan`
- `object_definition_scan`
- `style_learning`
- `sandbox_apply`
- `validation`
- `data_row_scan`
- `production_write`
- `model_call`

## CLI Decision

Use Typer for the eventual CLI command surface, but keep CLI commands thin.

The CLI layer may:

- Parse user arguments.
- Load config/policy.
- Call safety-core services.
- Print sanitized output.
- Return proper exit codes.

The CLI layer must not:

- Own policy decisions.
- Own redaction logic.
- Open database connections in M1.
- Call a model API in M1.
- Implement conversion logic.

Command handlers should delegate to pure functions or small services that are easy to test without invoking a shell process.

## Config And Policy Decision

Use Pydantic models to validate:

- Connection profile shape.
- Engine names.
- Connection roles.
- Allowed/disallowed operations.
- Secret reference fields.
- Policy flags.

Validation must reject unknown or unsafe fields by default.

Allowed secret references:

```yaml
password_env: SQLSERVER_SOURCE_PASSWORD
```

Disallowed raw secret fields:

```yaml
password: actual-password
connection_string: Server=...;Password=...
```

The config loader must treat `configs/connections.example.yaml` as an example only. Future real local config files must remain ignored by Git.

## Operation Authorization Decision

Authorization must be centralized in `policy/authorization.py`.

Every future command that performs a sensitive operation must ask the authorization layer:

```text
is operation X allowed for connection profile Y under policy Z?
```

The command must not inline these decisions.

M1 must prove:

- `sandbox_apply` is allowed only for PostgreSQL profiles with `role: sandbox`.
- `data_row_scan` is denied for all current roles.
- `production_write` is denied for all current roles.
- Source SQL Server profiles cannot run `style_learning`.
- PostgreSQL sandbox profiles cannot run `metadata_scan`.

## Redaction Decision

Redaction belongs in `redaction/`.

M1 redaction should detect credential-like and connection-string-like content before it reaches:

- Logs.
- Model-bound payloads.
- Reports.
- Lessons.

M1 does not need perfect secret detection, but it must catch common high-risk patterns and return a hard failure when used in model-bound mode.

Examples to detect:

- `password=...`
- `pwd=...`
- `User Id=...;Password=...`
- PostgreSQL URLs containing credentials.
- SQL Server connection strings containing credentials.
- Token-like key/value pairs.

## M1 Allowed Modules

M1 implementation may create:

- `cli/` as a thin shell.
- `config/` for config loading and validation.
- `policy/` for policy models and authorization.
- `redaction/` for secret detection/redaction.
- `audit/` for event and policy-check schemas.
- `core/` for shared errors and result types.
- `tests/unit/` for safety-core tests.

## M1 Explicitly Deferred Modules

Do not create these in M1:

- `db/`
- `scanner/`
- `model/`
- `converter/`
- `validation/` runtime that connects to PostgreSQL
- `apply/`
- `migration_runs/` runtime executor
- SQL parser/converter implementation

Those belong to later milestones after the safety core exists.

## M1 Implementation Boundaries

M1 may:

- Parse and validate local example config/policy files.
- Refuse unsafe config shapes.
- Authorize or deny operation/profile combinations.
- Detect/redact credential-like strings.
- Define audit event schemas.
- Provide dry, non-DB CLI commands if needed for verification.

M1 must not:

- Connect to SQL Server.
- Connect to PostgreSQL.
- Call internal model API.
- Generate migration SQL.
- Apply SQL anywhere.
- Create real migration run outputs except test fixtures if explicitly scoped.

## Follow-Up Issues

This ADR creates the next two issue contracts:

- `work_items/issues/M1_2_CONFIG_AND_POLICY_SCHEMA.md`
- `work_items/issues/M1_3_OPERATION_AUTHORIZATION.md`

M1.4 Redaction Utility and M1.5 Event And Policy Check Logging Schema should follow after M1.2 and M1.3 are reviewed.

## Consequences

Positive:

- The project gets a clear package shape before code appears.
- Security boundaries are represented as modules, not scattered conditionals.
- Tests can target pure safety-core logic before any database access exists.
- Future CLI commands can grow without owning policy decisions.

Tradeoffs:

- Typer and Pydantic add dependencies.
- The scaffold is slightly more structured than a tiny script.
- Some code will feel abstract before database features exist.

The tradeoff is acceptable because this tool handles sensitive database workflows and needs strong review boundaries from the start.

## Verification

M1.1 is design-only.

Verification for this ADR:

- It introduces no application code.
- It introduces no database connector.
- It introduces no model runtime.
- It preserves sandbox-only apply.
- It creates follow-up issue contracts for M1.2 and M1.3.

