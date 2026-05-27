# Definition Of Done

## Universal Done

A task is done when:

- Scope matches the issue.
- Out-of-scope items were not implemented.
- Changed files are listed.
- Verification is performed or a reason is documented.
- Safety constraints are satisfied.
- Follow-up work is captured.
- Next prompt exists when another task should continue.

## Documentation Done

Documentation is done when:

- It matches `docs/00_SOURCE_OF_TRUTH.md`.
- It does not weaken sandbox-only or secret-handling policy.
- It contains concrete rules, not only aspirations.
- It names out-of-scope behavior.
- It can guide a future agent without extra explanation.

## Policy Done

Policy work is done when:

- Allowed and disallowed behavior are explicit.
- Refusal conditions are explicit.
- Tests or review checklist items are defined.
- Conflict resolution order is clear.
- Security-sensitive changes are highlighted.

## CLI Done

CLI work is done when:

- Command behavior is documented.
- Unsafe operations refuse clearly.
- Output is sanitized.
- Tests cover success and refusal paths.
- The command does not perform hidden database writes.

## Database-Touching Done

Database-touching work is done only when:

- Connection role is checked.
- Operation authorization is checked.
- Credentials are not logged.
- No data rows are scanned unless future scope explicitly allows it.
- Apply, if present, is sandbox-only and confirmation-gated.
- Negative tests prove non-sandbox targets are refused.

## Model-Touching Done

Model-touching work is done only when:

- Prompt template ID is recorded.
- Inputs are redacted before model call.
- Redaction failure aborts the call.
- Model logs exclude secrets.
- Tests include credential-like strings.
- Outputs are stored as drafts, not final truth.

## Migration Artifact Done

Migration artifacts are done when:

- They are stored in the expected run directory.
- Source and generated SQL are separated.
- JSON/JSONL schemas are stable enough for later processing.
- Failures are included.
- Manual-review status is visible.

## Not Done If

Work is not done if:

- It relies on a real secret in the repo.
- It requires production access.
- It silently broadens scope.
- It lacks a refusal path for unsafe operations.
- It claims full migration correctness without validation and human review.

