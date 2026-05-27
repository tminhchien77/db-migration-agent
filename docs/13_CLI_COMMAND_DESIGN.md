# CLI Command Design

## Command Philosophy

The CLI should expose migration as clear stages. Commands should be boring, explicit, and safe by default.

Base command name used in examples:

```text
dbma
```

Implementation may choose another executable name, but documentation should keep command semantics stable.

## Commands

### `init`

Purpose:

- Create local project structure and default config templates.

Example:

```text
dbma init
```

Must not:

- Create credentials.
- Connect to databases.
- Start migration.

### `connection test`

Purpose:

- Test whether a named connection profile can connect.

Examples:

```text
dbma connection test --name sqlserver_source
dbma connection test --name postgres_sandbox
```

Rules:

- Do not print credentials.
- Print only sanitized connection identity.
- Refuse unknown target roles for apply-capable commands.

### `scan`

Purpose:

- Scan SQL Server metadata and object definitions.

Example:

```text
dbma scan --source sqlserver_source --schemas dbo
```

Outputs:

- Inventory.
- Dependencies.
- Source object SQL.

Must not scan data rows.

### `classify`

Purpose:

- Classify objects into complexity level 1, 2, or 3.

Example:

```text
dbma classify --run 2026-05-27_143000
```

Outputs:

- Classification JSON.
- Notes.

### `plan`

Purpose:

- Create dependency-aware migration batches.

Example:

```text
dbma plan --run 2026-05-27_143000 --max-objects 20
```

Outputs:

- `plan.json`.
- `batches/*.json`.

### `convert`

Purpose:

- Generate PostgreSQL draft SQL for selected objects or batches.

Examples:

```text
dbma convert --run 2026-05-27_143000 --batch batch_001
dbma convert --run latest --object dbo.Customer
```

Rules:

- Write drafts to run artifacts.
- Record assumptions.
- Do not apply.

### `apply-sandbox`

Purpose:

- Apply generated SQL to PostgreSQL sandbox after confirmation.

Example:

```text
dbma apply-sandbox --run 2026-05-27_143000 --batch batch_001 --target postgres_sandbox
```

Rules:

- Target must be PostgreSQL sandbox.
- Ask explicit confirmation.
- Refuse production.
- Log outcome.

### `validate`

Purpose:

- Validate converted/applied objects.

Example:

```text
dbma validate --run 2026-05-27_143000 --batch batch_001
```

Outputs:

- Validation result JSON.
- Sanitized error logs.

### `report`

Purpose:

- Produce human-readable migration report.

Example:

```text
dbma report --run 2026-05-27_143000
```

Outputs:

- Markdown report.
- Optional JSON summary.

### `learn-style`

Purpose:

- Learn PostgreSQL style from approved sample/dev database.

Example:

```text
dbma learn-style --connection postgres_sample --schemas public
```

Rules:

- Use sample/dev only.
- Do not read data rows.

### `lessons`

Purpose:

- Manage lessons captured from conversions.

Examples:

```text
dbma lessons list --run latest
dbma lessons summarize --run latest
dbma lessons promote --lesson lesson_00042
```

Promotion must require human approval.

## Global Flags

Recommended global flags:

- `--config`.
- `--run`.
- `--quiet`.
- `--json`.
- `--dry-run`.
- `--no-model`.

`--dry-run` must never apply SQL.

