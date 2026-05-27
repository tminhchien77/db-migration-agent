# Agent Workflow

## Overview

The system is organized as cooperating agents coordinated by a Python orchestrator.

Agents are logical responsibilities, not necessarily separate processes. The orchestrator may implement them as modules, classes, functions, model calls, or workflow steps.

## Agent Sequence

1. Inventory Agent scans source metadata.
2. PostgreSQL Style Learning Agent extracts target style examples.
3. Complexity Classifier Agent assigns level 1, 2, or 3.
4. Converter Agent creates PostgreSQL drafts.
5. Validation Agent checks syntax and sandbox behavior.
6. Reviewer Agent inspects generated output and flags risk.
7. Lesson Agent summarizes reusable lessons.

## Workflow Stages

### Stage 1: Inventory

Inputs:

- SQL Server connection profile name.
- Scan policy.

Outputs:

- Object inventory.
- Dependency graph.
- Source SQL definitions.
- Object metadata.

Rules:

- Do not scan data rows.
- Do not store credentials.
- Store sanitized metadata only.

### Stage 2: Style Learning

Inputs:

- PostgreSQL sample/dev connection profile.
- Approved schemas or objects.

Outputs:

- Naming style notes.
- Type usage notes.
- Function/procedure conventions.
- Error-handling conventions.
- SQL formatting examples.

Rules:

- Use only sample/dev database.
- Do not learn from production.
- Do not send sensitive rows to model.

### Stage 3: Classification

Inputs:

- Inventory.
- Source definitions.
- Dependency graph.
- Conversion rules.

Outputs:

- Complexity level per object.
- Reasoning summary.
- Risk tags.
- Manual-review indicators.

### Stage 4: Planning

Inputs:

- Inventory.
- Classifications.
- Dependency graph.
- User-selected scope.

Outputs:

- Ordered migration batches.
- Apply readiness flags.
- Review requirements.

### Stage 5: Conversion

Inputs:

- Source object definition.
- Object dependencies.
- Style guide.
- Lessons.
- Conversion rules.

Outputs:

- PostgreSQL draft SQL.
- Conversion notes.
- Assumptions.
- Unsupported constructs.

### Stage 6: Review

Inputs:

- Source SQL.
- Generated PostgreSQL SQL.
- Conversion notes.
- Rules and lessons.

Outputs:

- Review findings.
- Required fixes.
- Risk status.
- Human review checklist.

### Stage 7: Sandbox Apply

Inputs:

- Reviewed PostgreSQL draft.
- Sandbox target profile.
- Human confirmation.

Outputs:

- Apply log.
- Database errors.
- Created/changed sandbox objects.

Rules:

- Must ask user confirmation.
- Must refuse non-sandbox target.
- Must log the confirmation result.

### Stage 8: Validation

Inputs:

- Applied sandbox objects.
- Generated SQL.
- Source metadata.
- Test cases.

Outputs:

- Validation result.
- Error details.
- Suggested fixes.
- Follow-up tasks.

### Stage 9: Lessons

Inputs:

- Conversion attempts.
- Errors.
- Fixes.
- Review findings.

Outputs:

- Lessons JSONL.
- Prompt improvement notes.
- Rule candidates.

## Agent Handoff Contract

Every agent output must include:

- `run_id`.
- `object_id` when object-specific.
- `agent_name`.
- `status`.
- `inputs_ref`.
- `outputs_ref`.
- `timestamp`.
- `policy_checks`.

No agent may pass secrets to another agent.

