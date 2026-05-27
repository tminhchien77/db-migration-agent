# Product Vision

## Goal

`db-migration-agent` helps SQL developers migrate SQL Server schema objects to PostgreSQL with higher speed, better traceability, and lower review fatigue.

The product should feel like a careful migration workbench, not a black-box auto-migrator.

## Product Principles

- Human-led, AI-assisted.
- Local-first CLI workflow.
- Sandbox-only execution.
- Evidence over optimism.
- Small, inspectable migration batches.
- Repeatable run artifacts.
- Learn from project-specific PostgreSQL style.
- Never expose credentials or production data rows to the model.

## User Value

The tool should help a SQL developer:

- Discover all SQL Server schema objects.
- Understand migration complexity before conversion begins.
- Prioritize easy wins and risky objects separately.
- Convert schema objects with consistent PostgreSQL style.
- Validate generated SQL in a sandbox.
- Capture errors, fixes, and lessons for future objects.
- Produce reports that explain what changed and what still needs review.

## What Success Looks Like

An MVP is successful when it can:

- Scan SQL Server metadata through a controlled connector.
- Produce an inventory without leaking secrets.
- Classify object complexity into level 1, 2, or 3.
- Generate a migration plan ordered by dependencies and risk.
- Convert selected objects into PostgreSQL drafts.
- Ask for confirmation before sandbox apply.
- Apply only to a configured PostgreSQL sandbox.
- Validate syntax and selected behavioral assumptions.
- Record JSON/JSONL logs and lessons.
- Produce a clear migration report for human review.

## Product Anti-Goals

The tool must not become:

- A production deployment tool.
- A data replication tool.
- A credential manager.
- A database administration console.
- A replacement for SQL developer review.
- A system where AI directly controls sensitive database access.

## Migration Philosophy

The migration process is iterative:

1. Inventory the source.
2. Classify complexity.
3. Learn PostgreSQL style.
4. Plan small batches.
5. Convert objects.
6. Review generated SQL.
7. Apply to sandbox after confirmation.
8. Validate.
9. Capture lessons.
10. Repeat with improved context.

The tool should optimize for repeatability and auditability rather than speed alone.

