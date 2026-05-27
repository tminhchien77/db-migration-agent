# Human Approval Policy

## Principle

The tool assists; the human approves.

Any action that changes a database state, even in sandbox, requires clear user intent.

## Approval Required

Approval is required for:

- Applying generated SQL to PostgreSQL sandbox.
- Re-applying fixed SQL to PostgreSQL sandbox.
- Marking level 2 or level 3 objects as accepted.
- Promoting a lesson into a stable conversion rule.
- Expanding scan scope to additional schemas.

## Approval Not Required

Approval is not required for:

- Reading local docs.
- Creating run directories.
- Static analysis of already-scanned objects.
- Generating draft SQL files.
- Generating reports.
- Summarizing lessons.

## Sandbox Apply Confirmation

Before `apply-sandbox`, the CLI must display:

- Target connection profile name.
- Target role.
- Run ID.
- Batch ID.
- Number of objects.
- Number of statements.
- Output path for apply log.
- Clear warning that only sandbox is allowed.

The user must type an exact confirmation phrase.

Default phrase:

```text
APPLY SANDBOX
```

## Cancellation

If the phrase does not match exactly:

- Do not apply.
- Log `sandbox_apply_cancelled`.
- Preserve generated SQL unchanged.
- Return a clear message.

## Refusal Conditions

The CLI must refuse apply when:

- Target profile role is not `sandbox`.
- Target engine is not PostgreSQL.
- Policy disables apply.
- Required generated SQL artifacts are missing.
- User confirmation is absent.
- The command attempts production target apply.

## Approval Log

Approval log entry:

```json
{
  "timestamp": "2026-05-27T14:45:00+07:00",
  "run_id": "2026-05-27_143000",
  "batch_id": "batch_001",
  "event_type": "sandbox_apply_confirmed",
  "target_profile": "postgres_sandbox",
  "confirmation_phrase_matched": true,
  "approved_by": "local_cli_user"
}
```

Do not log OS usernames or sensitive machine details unless policy later requires it.

