---
name: Epic
about: Milestone or large feature group
title: "[EPIC] "
labels: "status:needs-design"
assignees: ""
---

## Goal

What larger outcome does this epic deliver?

## Milestone

Example: `M1 Safety Core`

## Scope

- 

## Out Of Scope

- 

## Safety Constraints

- Does this touch a database? `yes/no`
- Does this call a model? `yes/no`
- Can this expose credentials? `yes/no`
- Can this write to a database? `yes/no`
- Required refusal behavior:

## Child Issues

- [ ] 

## Acceptance Criteria

- [ ] 

## Verification Plan

- 

## Dependencies

- 

## Next Prompt

You are Product Owner Agent for db-migration-agent.

Task:
Break this epic into small issue contracts.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/02_ISSUE_SYSTEM.md
- docs/vibecode/07_MILESTONE_ROADMAP.md

Constraints:
- Keep work small and reviewable.
- Do not add production apply.
- Do not add data migration.
- Do not include credentials or production rows.

Deliverables:
- Child issue list.
- Labels.
- Acceptance criteria.
- Next prompt for each child issue.

Stop when:
- Each child issue is independently implementable and verifiable.

