# Issue System

## Purpose

Issues are work contracts. They prevent vague prompts from becoming unsafe code.

Every meaningful task should have:

- Goal.
- Scope.
- Out of scope.
- Safety constraints.
- Deliverables.
- Acceptance criteria.
- Verification plan.
- Next prompt.

## Issue Types

| Type | Use |
| --- | --- |
| `EPIC` | A milestone or feature group. |
| `DESIGN` | Architecture, policy, or workflow decision. |
| `TASK` | Small implementation or docs unit. |
| `SECURITY` | Safety rule, database access, secret handling, redaction. |
| `TEST` | Tests, fixtures, verification cases. |
| `BUG` | Confirmed defect. |
| `SPIKE` | Time-boxed exploration. |

## Label Taxonomy

Area labels:

```text
area:docs
area:cli
area:config
area:policy
area:prompt
area:scanner
area:converter
area:validation
area:logging
area:reporting
area:security
area:vibecode
```

Risk labels:

```text
risk:low
risk:medium
risk:high
risk:database-touching
```

Status labels:

```text
status:needs-design
status:ready
status:blocked
status:in-progress
status:needs-review
status:approved
```

Phase labels:

```text
phase:M0-operating-system
phase:M1-safety-core
phase:M2-offline-workbench
phase:M3-prompt-runtime
phase:M4-read-only-scanner
phase:M5-converter-mvp
phase:M6-review-validation
phase:M7-sandbox-apply
phase:M8-error-fix-loop
phase:M9-procedures-functions-triggers
```

## Issue Size Rule

An issue is too large if it:

- Changes more than one major subsystem.
- Adds DB access and model access at the same time.
- Adds apply behavior and validation behavior together.
- Cannot be verified with clear commands or artifact checks.
- Requires more than one PR to review sanely.

Split large issues before implementation.

## Safety Constraints Section

Every issue must answer:

- Does this touch a database?
- Does this call a model?
- Can this expose credentials?
- Can this write to a database?
- Does this create runtime artifacts?
- What must be refused?

If the answer is unknown, the issue is not ready.

## Acceptance Criteria Quality

Good acceptance criteria are observable:

- `config loader rejects raw password fields`.
- `apply command refuses target role != sandbox`.
- `model call is aborted when redaction detects connection string`.

Weak acceptance criteria are vague:

- `make it secure`.
- `improve migration`.
- `handle errors better`.

## Next Prompt Requirement

Every issue must include a `Next Prompt` section. This is the handoff text an agent can use to continue the task without guessing.

The next prompt must include:

- Role.
- Task.
- Files to read first.
- Constraints.
- Deliverables.
- Stop condition.

## Issue Readiness Checklist

An issue is ready when:

- Scope is clear.
- Out of scope is explicit.
- Risk labels are assigned.
- Acceptance criteria are testable.
- Verification plan exists.
- Next prompt exists.
- Dependencies are listed.

