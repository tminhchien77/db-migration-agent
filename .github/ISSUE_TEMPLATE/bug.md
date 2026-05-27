---
name: Bug
about: Confirmed defect or regression
title: "[BUG] "
labels: "status:needs-review"
assignees: ""
---

## Summary

What is broken?

## Expected Behavior

What should happen?

## Actual Behavior

What happens instead?

## Impact

- Risk level:
- Affected area:
- Database touching: `yes/no`
- Model touching: `yes/no`

## Reproduction

Steps or artifact references:

1. 
2. 
3. 

## Safety Constraints

- Do not include credentials.
- Do not include production rows.
- If logs are attached, sanitize them first.
- If database access is involved, identify the connection role.

## Acceptance Criteria

- [ ] Bug is fixed or explicitly mitigated.
- [ ] Regression test or verification is added.
- [ ] Safety policy is preserved.

## Verification Plan

- 

## Next Prompt

You are Bug Fix Agent for db-migration-agent.

Task:
Fix the reported defect with the smallest safe change.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/08_DEFINITION_OF_DONE.md
- docs/vibecode/09_REVIEW_CHECKLISTS.md

Constraints:
- Do not broaden scope beyond the bug.
- Do not add credentials or production rows.
- Preserve sandbox-only apply.
- Add regression verification.

Deliverables:
- Fix.
- Regression test or verification evidence.
- Short explanation of root cause.

Stop when:
- The bug no longer reproduces and verification is documented.

