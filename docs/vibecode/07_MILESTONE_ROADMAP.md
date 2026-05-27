# Vibecode Milestone Roadmap

## M0: Operating System

Goal:

- Establish the collaboration system before application code.

Deliverables:

- Git workflow.
- Issue templates.
- PR contract.
- PO contract.
- Next prompt protocol.
- Agent handoff rules.
- Definition of done.
- Review checklists.
- First work item backlog.

Exit criteria:

- Future work can be split into safe issues.
- PR review has a safety checklist.
- Next prompt protocol exists.

## M1: Safety Core

Goal:

- Build non-DB safety foundations.

Deliverables:

- Config loader.
- Policy loader.
- Operation authorization.
- Secret redaction.
- Refusal errors.
- Tests for unsafe inputs.

Exit criteria:

- Tool can reject unsafe configs and operations without connecting to any database.

## M2: Offline Workbench

Goal:

- Develop workflow using fixtures only.

Deliverables:

- SQL Server fixture objects.
- Offline inventory from files.
- Classification from files.
- Planning from files.
- Run directory creation.
- JSON/JSONL logs.

Exit criteria:

- Core workflow runs without database or model access.

## M3: Prompt Runtime

Goal:

- Safely call the internal model API.

Deliverables:

- Prompt template loader.
- Redacted prompt builder.
- Model client interface.
- Model call logs.
- Abort on redaction failure.

Exit criteria:

- Model can process sanitized fixture artifacts only.

## M4: Read-only Scanner

Goal:

- Read SQL Server metadata and object definitions only.

Deliverables:

- `connection test`.
- `scan`.
- Inventory JSON.
- Dependency graph.
- Source object SQL artifacts.

Exit criteria:

- No data rows are scanned.
- Logs prove read-only metadata/object-definition behavior.

## M5: Converter MVP

Goal:

- Convert level 1 tables and simple views from artifacts.

Deliverables:

- Table converter workflow.
- Simple view converter workflow.
- Conversion notes.
- Reviewer prompt integration.

Exit criteria:

- Draft PostgreSQL SQL is generated and reviewed from sanitized artifacts.

## M6: Review And Validation Artifacts

Goal:

- Improve confidence before sandbox apply.

Deliverables:

- Static validation.
- Reviewer Agent outputs.
- Validation result format.
- Report command.

Exit criteria:

- User can inspect risk, gaps, and readiness before any apply.

## M7: Sandbox Apply

Goal:

- Apply generated SQL only to PostgreSQL sandbox after confirmation.

Deliverables:

- `apply-sandbox`.
- Target role enforcement.
- Exact confirmation phrase.
- Apply logs.
- Refusal tests.

Exit criteria:

- Non-sandbox apply is impossible through the CLI.

## M8: Error Fix Loop

Goal:

- Convert sandbox failures into fix candidates and lessons.

Deliverables:

- PostgreSQL error capture.
- Fix prompt.
- Fix candidate artifacts.
- Lesson summaries.

Exit criteria:

- Errors become traceable learning without hiding failures.

## M9: Procedures, Functions, And Triggers

Goal:

- Add careful support for complex object types.

Deliverables:

- Function conversion.
- Procedure analysis/conversion.
- Trigger conversion with semantic risk flags.
- Level 3 analysis-only behavior.

Exit criteria:

- Complex objects are handled conservatively with manual review paths.

