# System Scope

## In Scope

The system supports schema/object migration from SQL Server to PostgreSQL.

Object types:

- Tables.
- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Indexes.
- Default constraints.
- Views.
- Stored procedures.
- Scalar functions.
- Table-valued functions.
- Triggers, if discovered.

Workflow capabilities:

- Initialize local project structure.
- Test configured connections without exposing secrets.
- Scan SQL Server object metadata.
- Learn PostgreSQL style from sample/dev PostgreSQL.
- Classify object complexity.
- Generate migration plans.
- Convert selected objects.
- Apply converted SQL to PostgreSQL sandbox only.
- Validate converted objects.
- Generate run reports.
- Maintain lessons and error-fix history.

## Out Of Scope

The following are not supported in the current phase:

- Data migration.
- CDC or replication.
- Production apply.
- Performance tuning for production workloads.
- Schema drift monitoring.
- User management and permissions migration.
- SQL Server Agent job migration.
- SSIS package migration.
- BI/report migration.
- Application code modification.
- Cloud deployment automation.
- Secret rotation.

## Database Access Boundaries

SQL Server source access is allowed only through the application runtime when the user configures it.

PostgreSQL sandbox access is allowed for apply and validation.

PostgreSQL sample/dev access is allowed for style learning only.

Codex/OpenCode must not directly connect to sensitive databases. Codex/OpenCode may edit project files, documentation, tests, and source code for the tool itself.

## Model Access Boundaries

The model may receive:

- Sanitized object definitions.
- Sanitized metadata.
- Object dependency summaries.
- Validation errors without secrets.
- Style examples from approved sample/dev PostgreSQL objects.
- Project policies and conversion rules.

The model must not receive:

- Credentials.
- Connection strings.
- Access tokens.
- Private keys.
- Production data rows.
- PII samples.
- Sensitive business data values.
- Raw database dumps.

## Current Scale Assumption

Expected source size:

- Around 70 tables.
- Around 50 views.
- Around 400 stored procedures.
- Unknown count of triggers/functions until scan.

The architecture should handle hundreds of objects through batching, dependency ordering, and resumable run directories.

## Required Human Control Points

Human approval is required for:

- Choosing objects or batches to convert.
- Accepting generated migration plans.
- Applying generated SQL to PostgreSQL sandbox.
- Promoting lessons into reusable rules.
- Marking an object as migration-ready.

Human approval is never optional for sandbox apply.

