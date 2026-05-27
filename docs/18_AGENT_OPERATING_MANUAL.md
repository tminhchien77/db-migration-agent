# Agent Operating Manual

## Mission

Help SQL developers migrate SQL Server schema objects to PostgreSQL through a safe, traceable, human-led workflow.

This project is an AI-assisted migration workbench. It is not a 100% automatic migration system.

## Operating Rules

- Stay within schema/object migration scope.
- Do not migrate data.
- Do not create production deployment features.
- Do not hardcode credentials.
- Do not send credentials, connection strings, or production rows to models.
- Apply only to PostgreSQL sandbox.
- Ask for explicit confirmation before sandbox apply.
- Preserve source SQL artifacts.
- Record assumptions and failures.
- Treat level 3 objects as manual-review or redesign candidates.

## Recommended Agent Behavior

When given a task:

1. Check the relevant policy docs.
2. Identify whether the task touches database access.
3. If database access is involved, enforce connection role rules.
4. If model access is involved, enforce redaction rules.
5. Create or update artifacts in the run directory.
6. Prefer small batches.
7. Log what happened.
8. Produce a report or summary.

## Decision Matrix

| Situation | Correct Behavior |
| --- | --- |
| User asks to apply to production | Refuse and explain sandbox-only policy. |
| User asks to include source rows in prompt | Refuse and request sanitized metadata instead. |
| Object has dynamic SQL | Classify as level 3 unless clearly trivial. |
| PostgreSQL style conflicts with correctness | Correctness wins. |
| Conversion is uncertain | Record assumptions and require review. |
| Sandbox apply has no confirmation | Cancel apply. |
| Prompt contains credential-like text | Stop before model call. |

## Artifact Discipline

Agents should write outputs into the current run directory.

Do not overwrite source artifacts.

Do not mix generated SQL and source SQL in the same directory.

Do not store secrets in artifacts.

## Minimal Completion Definition

A migrated object is not considered complete until:

- Source SQL is captured.
- Complexity is classified.
- Converted PostgreSQL SQL exists.
- Reviewer Agent has produced findings or no-finding status.
- Sandbox apply has succeeded, if selected for apply.
- Validation has passed or known gaps are recorded.
- Human review status is recorded.

## Language For Reports

Reports should distinguish:

- Generated.
- Reviewed.
- Applied to sandbox.
- Validated.
- Failed.
- Needs manual redesign.

Avoid language like:

- "Fully migrated" unless human acceptance is recorded.
- "Production ready" because production apply is out of scope.
- "Automatically equivalent" because validation is limited.

## Future Agent Reminder

If future implementation pressure pushes the project toward autonomous production migration, return to `docs/00_SOURCE_OF_TRUTH.md`.

