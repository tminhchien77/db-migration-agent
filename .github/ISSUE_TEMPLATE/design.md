---
name: Design
about: Architecture, policy, or workflow decision
title: "[DESIGN] "
labels: "status:needs-design"
assignees: ""
---

## Goal

What decision or design needs to be created?

## Context

Why is this design needed now?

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

## Options Considered

1. 
2. 
3. 

## Proposed Decision

Describe the recommended decision.

## Acceptance Criteria

- [ ] Decision is documented.
- [ ] Tradeoffs are recorded.
- [ ] Security impact is explicit.
- [ ] Follow-up implementation issues are identified.

## Verification Plan

- 

## Next Prompt

You are Migration Tool Architect Agent for db-migration-agent.

Task:
Produce a design decision for this issue.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/03_PR_CONTRACT.md

Constraints:
- Do not implement application code.
- Do not connect to any database.
- Do not weaken sandbox-only apply.
- Do not introduce credential handling that stores secrets in the repo.

Deliverables:
- Design doc or ADR.
- Tradeoff summary.
- Follow-up issue contracts.

Stop when:
- The decision is reviewable and implementation can be split safely.

