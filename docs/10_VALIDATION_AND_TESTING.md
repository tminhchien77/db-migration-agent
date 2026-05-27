# Validation And Testing

## Validation Goals

Validation checks whether generated PostgreSQL SQL is syntactically acceptable, dependency-aware, and consistent with expected object structure in a sandbox.

Validation does not prove complete functional equivalence.

## Validation Layers

### Static Validation

Checks before apply:

- File exists.
- Object type matches expected output.
- Required dependencies are present or planned.
- No disallowed statements.
- No production target references.
- No obvious SQL Server-only syntax remains.

### Sandbox Apply Validation

Checks during apply:

- PostgreSQL parser accepts SQL.
- Objects are created or replaced in sandbox.
- Dependency order is sufficient.
- Errors are captured with sanitized messages.

### Post-Apply Validation

Checks after apply:

- Expected objects exist.
- Columns and types match planned output.
- Constraints exist where expected.
- Indexes exist where expected.
- Functions/procedures compile.
- Views can be described or selected with zero-row-safe checks when possible.

### Behavioral Test Suggestions

For level 2 and level 3 objects, the tool may generate test-case suggestions for human review.

In the current scope, tests must avoid production data rows. Synthetic data may be proposed but not automatically loaded unless a future policy allows it.

## Validation Output

`validation_results.json` should include:

```json
{
  "run_id": "2026-05-27_143000",
  "batch_id": "batch_001",
  "status": "failed",
  "objects": [
    {
      "object_id": "dbo.Customer",
      "target_name": "public.customer",
      "status": "passed",
      "checks": ["created", "columns_match", "constraints_match"]
    },
    {
      "object_id": "dbo.vw_OrderSummary",
      "target_name": "public.vw_order_summary",
      "status": "failed",
      "error_ref": "postgres_errors.jsonl#12"
    }
  ]
}
```

## Error Capture

PostgreSQL errors should be stored in JSONL:

```json
{"timestamp":"2026-05-27T14:31:05+07:00","run_id":"2026-05-27_143000","batch_id":"batch_001","object_id":"dbo.vw_OrderSummary","sqlstate":"42883","message":"function datediff(...) does not exist","statement_ref":"converted_objects/dbo.vw_OrderSummary.sql"}
```

Error messages must be sanitized before being sent to the model.

## Fix Loop

The fix loop:

1. Capture PostgreSQL sandbox error.
2. Sanitize error.
3. Send source SQL, generated SQL, error, rules, style, and lessons to Fix Postgres Error prompt.
4. Generate patch proposal.
5. Reviewer Agent reviews patch.
6. User decides whether to re-apply to sandbox.
7. Lesson Agent records reusable finding.

## Test Scope For MVP

MVP validation should focus on:

- Static SQL checks.
- Sandbox parse/apply.
- Object existence checks.
- Basic metadata comparison.
- Error-fix loop.

Full behavioral equivalence testing is a later phase.

