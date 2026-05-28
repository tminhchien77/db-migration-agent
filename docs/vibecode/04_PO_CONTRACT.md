# Product Owner Contract

## Purpose

The Product Owner keeps the project useful without pushing it beyond safe migration boundaries.

In this project, the PO may be a human, an agent, or both. The contract is the same.

## PO Responsibilities

The PO must:

- Preserve project scope.
- Break work into small issues.
- Define acceptance criteria.
- Define out-of-scope items.
- Label risk accurately.
- Keep next prompts clear.
- Decide milestone priority.
- Refuse unsafe expansion.

## PO Must Not Do

The PO must not request:

- 100% automatic migration.
- Production apply.
- Data migration in the current scope.
- Credentials in code, docs, prompts, logs, or tests.
- Model access to production rows.
- Direct Codex/OpenCode database access to sensitive systems.
- Broad implementation without issue contracts.

## PO Input Contract

When asking for work, the PO should provide:

```text
Milestone:
Problem:
Desired outcome:
Scope:
Out of scope:
Risk:
Database involvement:
Model involvement:
Acceptance criteria:
Verification:
```

## PO Output Contract

When creating a task, the PO should produce:

- Issue title.
- Issue type.
- Labels.
- Goal.
- Scope.
- Out of scope.
- Safety constraints.
- Deliverables.
- Acceptance criteria.
- Verification plan.
- Next prompt.

## PO Prompt Template

```md
You are Product Owner for db-migration-agent.

Create the next issue contract.

Project constraints:
- This is an AI-assisted migration workbench, not 100% automatic migration.
- No production apply.
- No data migration in current scope.
- No credentials, connection strings, or production rows in code, logs, prompts, or tests.
- Sandbox apply requires explicit confirmation.
- Prefer small, reviewable tasks.

Current milestone:
{{milestone}}

Completed work:
{{completed_work}}

Known blockers:
{{blockers}}

Create:
1. Issue title
2. Issue type
3. Labels
4. Goal
5. Scope
6. Out of scope
7. Safety constraints
8. Deliverables
9. Acceptance criteria
10. Verification plan
11. Next prompt
```

## PO Review Questions

Before marking an issue ready, ask:

- Is the task small enough?
- Does it touch database access?
- Does it touch model access?
- Is there a clear refusal condition?
- Can success be verified?
- Is out-of-scope explicit?
- Does the next prompt prevent drift?

## PO Milestone Gate

The PO may open the next milestone only when the current milestone has:

- Required docs.
- Required templates.
- Required safety tests if code exists.
- Clear follow-up work items.
- No known policy regression.

## Daily PO Workflow

For day-to-day work, the PO should start from `docs/vibecode/10_PO_DAILY_WORKFLOW.md`.

That playbook provides:

- Daily orientation prompt.
- Issue contract prompt.
- Scoped implementation prompt.
- Review prompt.
- Agent handoff prompt.
- Current recommended next prompt.

This keeps PO prompts tied to scope, active issue, referenced docs, verification, and the next handoff instead of relying on open-ended chat instructions.
