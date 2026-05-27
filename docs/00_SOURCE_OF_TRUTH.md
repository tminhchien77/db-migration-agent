# Source Of Truth

## Project Identity

`db-migration-agent` is a local CLI-based AI-assisted migration workbench for SQL developers.

The tool helps analyze, convert, review, and validate SQL Server schema objects into PostgreSQL-compatible schema objects. It is not a fully automatic migration product and must not be described or implemented as "one-click migration".

The intended user is a SQL developer or migration engineer who understands the source system and remains responsible for final review and approval.

## Current Scope

In scope:

- SQL Server schema/object inventory.
- SQL Server table, view, trigger, function, and stored procedure analysis.
- Object complexity classification.
- PostgreSQL DDL/procedural SQL draft generation.
- PostgreSQL style learning from a sample/dev PostgreSQL database.
- Human-reviewed migration plans.
- Sandbox-only apply against a PostgreSQL sandbox database.
- Validation and report generation.
- Logging and lesson capture for repeatable improvement.

Out of scope for the current phase:

- Data migration.
- Production database apply.
- Production deployment automation.
- Direct access by Codex/OpenCode to sensitive databases.
- Automatic credential discovery.
- Automatic conversion without human review.
- Hardcoded credentials, connection strings, or secrets.

## Non-Negotiable Constraints

- The tool may apply generated SQL only to a PostgreSQL sandbox target.
- Before any sandbox apply, the CLI must ask the user for explicit confirmation.
- The tool must never apply generated SQL to production PostgreSQL.
- The tool must never send credentials, connection strings, secret values, or production data rows to any model.
- The model may receive sanitized metadata and SQL definitions only after policy filtering.
- Codex/OpenCode is used to build this tool and must not directly access sensitive databases.
- PostgreSQL sample/dev database access is allowed only for style learning and must be treated as non-sensitive.

## Authoritative Decisions

If later docs, prompts, issues, or implementation ideas conflict with this file, this file wins.

If a requested feature would weaken sandbox-only apply, credential handling, human approval, or scope boundaries, the feature must be rejected or redesigned.

## Project Definition

This project is an AI-assisted migration workbench.

That means:

- AI proposes conversions.
- Deterministic tooling scans, organizes, validates, and records evidence.
- Human reviewers approve important decisions.
- Sandbox execution provides feedback.
- Lessons are captured to improve future conversions.

It does not mean:

- AI has unrestricted database access.
- Generated SQL is trusted by default.
- Production changes are performed automatically.
- Schema migration is complete without human review.

## Source And Target

Source database:

- SQL Server.
- Estimated size: about 70 tables, 50 views, 400 stored procedures.
- Triggers and functions are discovered during inventory scan.

Target database:

- PostgreSQL.
- Target apply is limited to PostgreSQL sandbox.
- A PostgreSQL sample/dev database may be used to learn local style conventions.

## Runtime Model

The application runtime is a Python orchestrator that calls an internal model API.

The orchestrator owns:

- Policy enforcement.
- Prompt assembly.
- Secret redaction.
- Object dependency ordering.
- Run directory management.
- Validation orchestration.
- Logs and lesson capture.

The model owns:

- SQL explanation.
- Conversion suggestions.
- Error-fix proposals.
- Review comments.
- Test-case suggestions.

The model does not own:

- Database connection management.
- Credentials.
- Apply decisions.
- Final migration approval.
- Production access.

