## Summary

What does this PR change?

## Linked Issue

Closes #

## Scope

- 

## Out Of Scope

- 

## Safety Checklist

- [ ] No credentials or real connection strings are committed.
- [ ] No production data rows are committed.
- [ ] No production apply path is introduced.
- [ ] No model prompt can receive secrets without redaction.
- [ ] No database write path exists unless sandbox-only and confirmation-gated.
- [ ] Scope matches the linked issue.
- [ ] Verification evidence is included below.

## Database / Model Impact

- Database touching: `yes/no`
- Model touching: `yes/no`
- If database touching, connection roles involved:
- If model touching, redaction path verified:

## Artifacts Changed

- 

## Verification

Commands/checks run:

```text

```

## Reviewer Notes

What should reviewers pay special attention to?

## Follow-Up / Next Prompt

```md
You are {{role}} for db-migration-agent.

Task:
{{next_task}}

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md

Constraints:
- Preserve sandbox-only apply.
- Do not add credentials or production data rows.

Deliverables:
- {{deliverables}}

Stop when:
- {{stop_condition}}
```

