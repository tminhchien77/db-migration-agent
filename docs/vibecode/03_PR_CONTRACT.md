# PR Contract

## Purpose

A pull request is not just a diff. It is proof that the change is scoped, reviewed, and safe enough to merge.

## Required PR Sections

Every PR should include:

- Summary.
- Linked issue.
- Scope.
- Out of scope.
- Safety checklist.
- Artifacts changed.
- Verification.
- Reviewer notes.
- Next prompt when follow-up work remains.

## Scope Discipline

The PR must match the linked issue.

If the implementation discovers extra work:

- Do not silently expand the PR.
- Add a follow-up issue.
- Mention the follow-up in the PR.

## Safety Checklist

Every PR must confirm:

```text
- [ ] No credentials or real connection strings are committed.
- [ ] No production data rows are committed.
- [ ] No production apply path is introduced.
- [ ] No model prompt can receive secrets without redaction.
- [ ] No database write path exists unless sandbox-only and confirmation-gated.
- [ ] Scope matches the linked issue.
- [ ] Verification evidence is included.
```

If an item is not applicable, write `N/A` with a reason.

## Review Order

Reviewers should evaluate in this order:

1. Does the PR violate source-of-truth policy?
2. Does it exceed issue scope?
3. Does it add database or model risk?
4. Are negative tests present for guardrails?
5. Are artifacts named and stored predictably?
6. Is the next prompt or follow-up clear?

## Database-Touching PRs

A PR is database-touching if it:

- Opens a database connection.
- Adds SQL execution.
- Reads SQL Server metadata.
- Reads PostgreSQL sample/dev schema.
- Applies SQL to sandbox.
- Validates objects in PostgreSQL.

Database-touching PRs require:

- `risk:database-touching`.
- Explicit operation role check.
- Test coverage for refused roles.
- Sanitized logging behavior.
- No hardcoded connection values.

## Model-Touching PRs

A PR is model-touching if it:

- Builds prompts.
- Calls internal model API.
- Parses model output.
- Logs model calls.
- Adds or changes prompt templates.

Model-touching PRs require:

- Redaction before model call.
- Abort behavior on redaction failure.
- Prompt template ID.
- Model call log design.
- Tests for credential-like strings.

## Merge Criteria

A PR can merge when:

- Linked issue is satisfied.
- Safety checklist is complete.
- Verification is documented.
- Reviewer concerns are resolved.
- Follow-up work is captured.

## Merge Blockers

Block merge if:

- Credentials are present.
- Production apply path exists.
- Sandbox apply lacks explicit confirmation.
- Production rows are in tests, prompts, or fixtures.
- Policy files are weakened without explicit design approval.
- PR scope hides unrelated changes.

