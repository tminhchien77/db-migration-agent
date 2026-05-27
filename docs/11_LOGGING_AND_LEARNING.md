# Logging And Learning

## Logging Goals

Logs must make migration runs auditable, resumable, and useful for learning.

Logs must not leak secrets.

## Log Formats

Use:

- JSON for state snapshots.
- JSONL for append-only event streams.
- Markdown for human reports.

## Required Event Fields

Each JSONL event should include:

```json
{
  "timestamp": "2026-05-27T14:30:00+07:00",
  "run_id": "2026-05-27_143000",
  "event_type": "object_converted",
  "agent_name": "Converter Agent",
  "object_id": "dbo.Customer",
  "object_type": "table",
  "status": "success",
  "message": "Converted table draft generated",
  "artifact_refs": ["converted_objects/dbo.Customer.sql"],
  "policy_checks": {
    "secrets_redacted": true,
    "sandbox_only": true
  }
}
```

## Event Types

Recommended event types:

- `run_started`.
- `connection_tested`.
- `inventory_scanned`.
- `style_learned`.
- `object_classified`.
- `plan_generated`.
- `object_converted`.
- `object_reviewed`.
- `sandbox_apply_requested`.
- `sandbox_apply_confirmed`.
- `sandbox_apply_cancelled`.
- `sandbox_apply_completed`.
- `validation_completed`.
- `postgres_error_captured`.
- `fix_candidate_generated`.
- `lesson_recorded`.
- `report_generated`.
- `run_completed`.

## Files

Recommended logs:

- `events.jsonl`.
- `model_calls.jsonl`.
- `policy_checks.jsonl`.
- `postgres_errors.jsonl`.
- `review_findings.jsonl`.
- `lessons.jsonl`.

## Model Call Logging

Model call logs should store:

- Prompt template ID.
- Object ID.
- Input artifact refs.
- Output artifact refs.
- Token/cost metadata if available.
- Redaction status.
- Model name or internal endpoint alias.

Model call logs should not store:

- Raw secrets.
- Raw credentials.
- Production data rows.

Raw prompt text may be stored only after redaction.

## Lesson Format

Lessons should be stored as JSONL:

```json
{
  "timestamp": "2026-05-27T15:05:00+07:00",
  "lesson_id": "lesson_00042",
  "source_pattern": "SQL Server DATEDIFF(day, a, b)",
  "postgres_pattern": "DATE_PART('day', b::timestamp - a::timestamp) or direct date subtraction when both are date",
  "object_refs": ["dbo.vw_OrderSummary"],
  "confidence": "medium",
  "requires_human_approval": true
}
```

## Learning Policy

Lessons are suggestions until approved.

The Lesson Agent may propose:

- Conversion-rule additions.
- Prompt wording changes.
- Style-guide refinements.
- Validation checks.

Only a human or explicit approved workflow may promote lessons into stable policy.

