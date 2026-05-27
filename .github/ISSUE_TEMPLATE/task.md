---
name: Task
about: Small implementation, docs, config, or workflow unit
title: "[TASK] "
labels: "status:ready"
assignees: ""
---

## Goal

What should be true after this task?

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

## Deliverables

- 

## Acceptance Criteria

- [ ] 

## Verification Plan

- 

## Dependencies

- 

## Next Prompt

You are Implementation Agent for db-migration-agent.

Task:
Complete this issue exactly as scoped.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/08_DEFINITION_OF_DONE.md

Constraints:
- Do not expand scope.
- Do not hardcode credentials.
- Do not add production apply.
- Do not add data migration.
- Follow the issue safety constraints.

Deliverables:
- Implement the listed deliverables only.
- Add or update tests/checks appropriate to the risk.
- Update docs only if needed for this task.

Stop when:
- Acceptance criteria pass.
- Verification is documented.
- Follow-up work is captured.

