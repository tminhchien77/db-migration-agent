---
name: Security
about: Safety policy, database access, redaction, or guardrail work
title: "[SECURITY] "
labels: "area:security,risk:high,status:needs-review"
assignees: ""
---

## Goal

What security or safety property must this issue establish?

## Threat / Risk

Describe the failure mode this issue prevents.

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

## Required Negative Cases

- [ ] 

## Deliverables

- 

## Acceptance Criteria

- [ ] Unsafe behavior is refused.
- [ ] Refusal path is tested or otherwise verified.
- [ ] Logs/errors are sanitized.
- [ ] Policy docs remain consistent.

## Verification Plan

- 

## Next Prompt

You are Policy Reviewer Agent for db-migration-agent.

Task:
Design or implement the security guardrail described in this issue.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/12_HUMAN_APPROVAL_POLICY.md
- docs/vibecode/09_REVIEW_CHECKLISTS.md
- configs/migration_policy.yaml
- configs/agent_policy.yaml

Constraints:
- Prefer refusal over risky fallback.
- Do not log credentials.
- Do not send credentials, connection strings, or production rows to the model.
- Do not permit production apply.

Deliverables:
- Guardrail change.
- Negative tests or verification evidence.
- Reviewer notes for residual risk.

Stop when:
- The unsafe path is blocked and evidence is recorded.

