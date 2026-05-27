# M1 Safety Core Work Item

## Goal

Build the non-database safety core before any scanner, converter, model runtime, or sandbox apply behavior exists.

M1 should make unsafe actions impossible or explicitly refused at the foundation level.

## Scope

M1 includes:

- Project/package scaffold decision.
- Config loading design and implementation.
- Policy loading design and implementation.
- Connection profile schema validation.
- Operation authorization by connection role.
- Secret and connection-string redaction utility.
- Refusal error design.
- JSON/JSONL event schema draft.
- Tests for safety behavior.

## Out Of Scope

- Real database connections.
- `connection test` implementation against real DB.
- SQL Server scanner.
- PostgreSQL style learning connector.
- Model API integration.
- Converter.
- Sandbox apply.
- Migration run execution against a database.
- Production deployment.

## Required Safety Behavior

The M1 implementation must refuse:

- Raw password values in committed config examples.
- Connection strings containing credentials.
- Operation `sandbox_apply` on non-sandbox profiles.
- Operation `metadata_scan` on PostgreSQL sandbox profiles.
- Operation `style_learning` on source SQL Server profiles.
- Any model-bound payload containing detected credentials.
- Any data-row-like payload marked as production sample.

## Suggested Issue Split

### M1.1 Project Scaffold Decision

Type:

- `DESIGN`

Labels:

- `area:cli`
- `area:config`
- `phase:M1-safety-core`
- `risk:medium`

Goal:

- Decide Python packaging, test framework, command entry approach, and config library.

Out of scope:

- Runtime implementation.
- Database connection.

### M1.2 Config And Policy Schema

Type:

- `TASK`

Labels:

- `area:config`
- `area:policy`
- `phase:M1-safety-core`
- `risk:medium`

Goal:

- Define and load config/policy schemas without database access.

Acceptance:

- Example configs parse.
- Invalid role/engine combinations fail.
- Raw secret fields fail.

### M1.3 Operation Authorization

Type:

- `SECURITY`

Labels:

- `area:policy`
- `area:security`
- `phase:M1-safety-core`
- `risk:high`

Goal:

- Implement authorization checks for operation + connection role.

Acceptance:

- `sandbox_apply` allowed only for PostgreSQL sandbox profile.
- `data_row_scan` denied for all current profiles.
- Production apply impossible by policy.

### M1.4 Redaction Utility

Type:

- `SECURITY`

Labels:

- `area:security`
- `area:prompt`
- `phase:M1-safety-core`
- `risk:high`

Goal:

- Detect and redact credential-like values before logs or model-bound payloads.

Acceptance:

- Password-like strings are detected.
- DSN-like strings are detected.
- Redaction failure can abort model-bound flow.

### M1.5 Event And Policy Check Logging Schema

Type:

- `DESIGN`

Labels:

- `area:logging`
- `area:policy`
- `phase:M1-safety-core`
- `risk:medium`

Goal:

- Define JSON/JSONL schema for safety events before runtime logging is implemented broadly.

Acceptance:

- Event fields are documented.
- Policy check result format is documented.
- Secret-free logging rules are explicit.

### M1.6 Safety Core Test Suite

Type:

- `TEST`

Labels:

- `area:security`
- `area:policy`
- `phase:M1-safety-core`
- `risk:high`

Goal:

- Add negative tests proving unsafe behavior is refused.

Acceptance:

- Tests cover raw secret rejection.
- Tests cover non-sandbox apply refusal.
- Tests cover production data row marker refusal.
- Tests cover allowed safe profile operations.

## M1 Exit Criteria

- Config and policy files can be loaded.
- Unsafe profiles are rejected.
- Operations are authorized by role.
- Redaction catches credential-like inputs.
- Refusal behavior is testable.
- No database connection code exists.
- No model API call exists.
- No converter exists.

## Verification

Future verification should include:

```text
run unit tests
run secret scan if available
show negative test cases for refused operations
show file tree proving no DB connector exists yet
```

## Next Prompt

You are Product Owner Agent for db-migration-agent.

Task:
Create the first M1 issue for project scaffold decision.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/02_ISSUE_SYSTEM.md
- docs/vibecode/04_PO_CONTRACT.md
- work_items/M1_SAFETY_CORE.md

Constraints:
- Do not implement code.
- Do not connect to any database.
- The issue must be small and design-only.
- Keep database and model access out of scope.

Deliverables:
- One `DESIGN` issue contract for M1.1 Project Scaffold Decision.
- Labels.
- Acceptance criteria.
- Verification plan.
- Next prompt for the architect/implementation agent.

Stop when:
- The M1.1 issue can be copied directly into GitHub.

