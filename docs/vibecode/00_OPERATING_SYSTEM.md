# M0 Operating System

## Purpose

M0 defines how humans, agents, issues, pull requests, prompts, and reviews work together while building `db-migration-agent`.

This is the operating system for the project. It exists so the tool can grow carefully without drifting into unsafe database access, accidental production apply, or unreviewable AI-generated code.

For daily Product Owner operation, start with `docs/vibecode/10_PO_DAILY_WORKFLOW.md`. That document turns the rules below into copy-ready prompt templates and a repeatable orient -> choose one work unit -> implement -> verify -> handoff loop.

## Project Posture

`db-migration-agent` is an AI-assisted migration workbench for SQL developers.

It is not:

- A 100% automatic migration tool.
- A production deployment tool.
- A data migration tool.
- A credential manager.
- A system where AI directly controls sensitive database access.

Every task, issue, PR, prompt, and implementation step must preserve this posture.

## Core Safety Invariants

These are non-negotiable:

- No hardcoded credentials.
- No real connection strings in repository files.
- No production data rows in prompts, logs, fixtures, tests, or model calls.
- No database apply except PostgreSQL sandbox apply.
- PostgreSQL sandbox apply requires explicit user confirmation.
- SQL Server access is read-only metadata/object-definition scan only.
- Codex/OpenCode may build the tool but must not directly access sensitive databases.
- Generated SQL is a draft until reviewed and validated.

## Operating Layers

The project is controlled through these layers:

| Layer | Purpose |
| --- | --- |
| Source of Truth | Foundational policy and scope in `docs/00_SOURCE_OF_TRUTH.md`. |
| Work Items | Milestone-level backlog and task contracts in `work_items/`. |
| Issues | Small units of work with scope, safety constraints, and acceptance criteria. |
| Branches | Isolated implementation or design work. |
| PRs | Reviewable change packages with safety checklist and verification evidence. |
| Daily Workflow | Product Owner entrypoint and prompt templates in `docs/vibecode/10_PO_DAILY_WORKFLOW.md`. |
| Next Prompts | Handoff instructions for the next agent or developer. |
| Reviews | Risk-based evaluation before merge. |
| Logs/Artifacts | Future runtime evidence for migration behavior. |

## Decision Order

When instructions conflict, use this order:

1. `docs/00_SOURCE_OF_TRUTH.md`.
2. Security and database access policy.
3. Migration and agent policies in `configs/`.
4. Current issue contract.
5. PR contract.
6. Agent or user prompt.
7. Implementation preference.

If a prompt asks for something unsafe, the agent must refuse or narrow the work.

## Work Unit Rule

Every non-trivial change should map to a work unit:

- Milestone item in `work_items/`.
- GitHub issue.
- Branch.
- PR.
- Review.
- Merge.

Tiny documentation corrections may be grouped, but database-touching or policy-touching work must always be isolated.

## Risk Levels

Use risk labels consistently:

| Risk | Meaning | Review Requirement |
| --- | --- | --- |
| `risk:low` | Docs, templates, fixtures with no executable behavior. | Normal review. |
| `risk:medium` | CLI, config, prompt assembly, logging, non-DB runtime behavior. | Focused review plus tests. |
| `risk:high` | Model runtime, redaction, scanner, validation, sandbox apply. | Security-focused review plus negative tests. |
| `risk:database-touching` | Any code path that opens a database connection. | Explicit policy review required. |

## Phase Gates

The project should pass these gates in order:

1. M0 Operating System.
2. M1 Safety Core.
3. M2 Offline Workbench.
4. M3 Prompt Runtime.
5. M4 Read-only Scanner.
6. M5 Converter MVP.
7. M6 Review and Validation Artifacts.
8. M7 Sandbox Apply.
9. M8 Error Fix Loop.
10. M9 Procedures, Functions, and Triggers.

Do not implement a later high-risk phase before the required safety foundations exist.

## Definition Of Control

The project is under control when:

- Every task has explicit scope and out-of-scope.
- Every PR has verification evidence.
- Every database-touching change has policy tests.
- Every model call path has redaction tests.
- Every apply path is sandbox-only and confirmation-gated.
- Every agent handoff includes a next prompt.
