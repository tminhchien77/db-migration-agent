# Agent Handoff

## Purpose

Agent handoff keeps work continuous without making the next agent guess.

Every handoff should communicate:

- What changed.
- What was verified.
- What remains.
- What is blocked.
- What the next agent should read.
- What the next agent must not do.

## Handoff Artifact

For large tasks, add a handoff section to the PR or issue:

```md
## Agent Handoff

Completed:
- ...

Changed files:
- ...

Verification:
- ...

Known risks:
- ...

Follow-up:
- ...

Next prompt:
...
```

## Agent Roles During Build

### Product Owner Agent

Creates issue contracts and milestone plans.

Does not implement code.

### Migration Tool Architect Agent

Designs architecture, workflow, policies, and boundaries.

Does not bypass security policy for convenience.

### Safety Core Implementation Agent

Builds config, policy, redaction, and refusal behavior.

Does not connect to databases in M1.

### CLI Implementation Agent

Builds command surfaces and dry-run behavior.

Does not implement high-risk behavior without policy checks.

### Prompt Runtime Agent

Builds model prompt assembly and logging.

Must enforce redaction before model calls.

### Scanner Agent

Builds read-only metadata/object-definition scan.

Must not scan data rows.

### Converter Agent

Builds conversion from artifacts.

Must treat generated SQL as draft.

### Validation Agent

Builds validation and sandbox error capture.

Must not apply to non-sandbox targets.

### Policy Reviewer Agent

Reviews security, scope, and safety behavior.

Can block merge.

## Handoff Checklist

Before ending a task, ensure:

- Files changed are listed.
- Tests or checks are listed.
- Known gaps are explicit.
- Follow-up work is captured.
- Next prompt exists.
- No unsafe instruction is passed forward.

## Interruption Recovery

If an agent resumes after interruption:

1. Read the current issue.
2. Read `docs/00_SOURCE_OF_TRUTH.md`.
3. Check changed files.
4. Check latest handoff.
5. Continue only within the task scope.

## Never Handoff Secrets

Do not include:

- Passwords.
- Tokens.
- Full connection strings.
- Production rows.
- Sensitive object samples.

Use artifact references and sanitized summaries instead.

