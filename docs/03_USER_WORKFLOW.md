# User Workflow

## Primary Workflow

The expected user is a SQL developer operating the local CLI.

Recommended sequence:

1. Initialize local project files.
2. Configure example connection files outside version-controlled secrets.
3. Test source and sandbox connections.
4. Scan SQL Server inventory.
5. Learn PostgreSQL style from sample/dev database.
6. Classify object complexity.
7. Generate migration plan.
8. Convert a small batch.
9. Review generated SQL.
10. Confirm sandbox apply.
11. Validate sandbox result.
12. Review report.
13. Capture lessons.
14. Repeat by batch.

## CLI Flow

```text
dbma init
dbma connection test --name sqlserver_source
dbma connection test --name postgres_sandbox
dbma scan --source sqlserver_source
dbma learn-style --connection postgres_sample
dbma classify --run latest
dbma plan --run latest
dbma convert --run latest --batch batch_001
dbma apply-sandbox --run latest --batch batch_001
dbma validate --run latest --batch batch_001
dbma report --run latest
dbma lessons summarize --run latest
```

Command names are design targets. Implementation may refine flags while preserving the safety model.

## User Responsibilities

The user must:

- Provide database connection settings securely.
- Confirm that sample/dev PostgreSQL is safe for style learning.
- Review migration plans.
- Review generated SQL.
- Confirm sandbox apply.
- Decide whether converted objects are acceptable.
- Keep production credentials out of prompts, logs, and examples.

## Tool Responsibilities

The tool must:

- Keep run artifacts organized.
- Redact secrets from logs and prompts.
- Avoid sending disallowed data to the model.
- Make sandbox-only apply explicit.
- Refuse unsupported production apply.
- Preserve original SQL Server definitions.
- Store generated PostgreSQL separately from source definitions.
- Record validation evidence.
- Produce reports that distinguish generated, applied, validated, failed, and manually reviewed objects.

## Batch Strategy

Migration should proceed in small batches.

Recommended order:

- Level 1 tables without complex computed/default behavior.
- Simple views.
- More complex tables with dependencies.
- Level 2 views/functions/procedures.
- Level 3 objects requiring manual redesign.

Large stored procedure sets should be grouped by dependency domain or business module when metadata permits.

## User Confirmation Example

Before sandbox apply, the CLI must show a summary:

```text
You are about to apply generated PostgreSQL SQL to sandbox target: postgres_sandbox.

Run: 2026-05-27_143000
Batch: batch_001
Objects: 12
Statements: 38

This command is allowed only for PostgreSQL sandbox databases.
Type APPLY SANDBOX to continue:
```

Any other response cancels the apply.

