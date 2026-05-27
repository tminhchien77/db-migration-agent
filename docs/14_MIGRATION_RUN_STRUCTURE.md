# Migration Run Structure

## Purpose

Every migration attempt should be stored under `migration_runs/` with a stable, inspectable structure.

The run directory is the audit trail.

## Directory Layout

```text
migration_runs/
  2026-05-27_143000/
    run_manifest.json
    inventory/
      inventory.json
      dependencies.json
      source_objects/
        dbo.Customer.sql
    style/
      style_profile.json
      style_guide.md
    classification/
      classification.json
      classification_notes.md
    plan/
      plan.json
      batches/
        batch_001.json
    converted/
      objects/
        dbo.Customer.sql
      notes/
        dbo.Customer.md
    review/
      review_findings.jsonl
      review_summary.md
    apply/
      sandbox_apply_log.jsonl
      applied_statements.jsonl
    validation/
      validation_results.json
      postgres_errors.jsonl
      fix_candidates/
        dbo.Customer.md
    lessons/
      lessons.jsonl
      lesson_summary.md
    reports/
      migration_report.md
      migration_report.json
    logs/
      events.jsonl
      model_calls.jsonl
      policy_checks.jsonl
```

## Run Manifest

`run_manifest.json` should include:

```json
{
  "run_id": "2026-05-27_143000",
  "created_at": "2026-05-27T14:30:00+07:00",
  "source_profile": "sqlserver_source",
  "sandbox_profile": "postgres_sandbox",
  "style_profile": "postgres_sample",
  "scope": {
    "schemas": ["dbo"],
    "object_types": ["table", "view", "procedure", "function", "trigger"]
  },
  "policy": {
    "sandbox_only_apply": true,
    "data_migration": false,
    "secrets_redaction": true
  },
  "status": "in_progress"
}
```

## Object ID Convention

Use stable source identifiers:

```text
<source_schema>.<object_name>
```

Examples:

- `dbo.Customer`.
- `dbo.vw_OrderSummary`.
- `dbo.usp_UpdateOrder`.

When filenames conflict with filesystem rules, use a reversible sanitized filename and keep the original ID in metadata.

## Batch File

`batch_001.json`:

```json
{
  "batch_id": "batch_001",
  "status": "planned",
  "objects": [
    {
      "object_id": "dbo.Customer",
      "object_type": "table",
      "complexity_level": 1,
      "dependencies": []
    }
  ],
  "requires_review": true,
  "apply_target": "postgres_sandbox"
}
```

## Artifact Rules

- Source SQL is immutable after scan.
- Converted SQL may be versioned by attempt if fixes are applied.
- Validation errors are append-only.
- Lessons are append-only until promoted.
- Reports can be regenerated.

## What Not To Store

Do not store:

- Raw credentials.
- Full connection strings with secrets.
- Production data rows.
- Database dumps.
- Large binary artifacts.

