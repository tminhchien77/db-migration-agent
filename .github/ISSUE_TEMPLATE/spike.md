---
name: Spike
about: Time-boxed exploration
title: "[SPIKE] "
labels: "status:needs-design"
assignees: ""
---

## Question

What are we trying to learn?

## Time Box

Example: `half day`, `1 day`, `2 hours`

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

## Expected Output

- Findings summary.
- Recommendation.
- Follow-up issue if needed.

## Acceptance Criteria

- [ ] Findings are documented.
- [ ] No unsafe code is merged.
- [ ] Follow-up is created if implementation is needed.

## Next Prompt

You are Spike Agent for db-migration-agent.

Task:
Explore the question in this issue and summarize findings.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/01_GIT_WORKFLOW.md

Constraints:
- Use a spike branch.
- Do not merge raw spike code.
- Do not connect to sensitive databases.
- Do not include credentials or production rows.

Deliverables:
- Findings.
- Recommendation.
- Follow-up issue contract if needed.

Stop when:
- The question is answered well enough to decide next steps.

