# MVP Roadmap

## Roadmap Principle

Build the tool in small, verifiable steps. Do not start with a broad autonomous migration system.

Each step should produce useful artifacts before the next step is built.

## Step 1: Project Skeleton And Policies

Deliver:

- Documentation.
- Prompt templates.
- Example configs.
- Run directory specification.

Success:

- Future agents understand boundaries and do not drift into data migration or production apply.

## Step 2: Config Loading And Secret References

Deliver:

- Config parser.
- Connection profile validation.
- Environment-variable secret references.
- Policy loading.

Success:

- Tool can validate config shape without printing secrets.

## Step 3: Connection Test

Deliver:

- `connection test` command.
- SQL Server source test.
- PostgreSQL sandbox test.
- PostgreSQL sample/dev test.

Success:

- Connections can be checked with sanitized output.

## Step 4: SQL Server Inventory Scan

Deliver:

- `scan` command.
- Object inventory.
- Source definitions.
- Dependency graph.

Success:

- Tables, views, procedures, functions, triggers, constraints, and indexes are captured without data rows.

## Step 5: Complexity Classification

Deliver:

- `classify` command.
- Rule-based first pass.
- Model-assisted classification for ambiguous objects.
- Level 1/2/3 output.

Success:

- The team can see migration risk distribution.

## Step 6: PostgreSQL Style Learning

Deliver:

- `learn-style` command.
- Style profile JSON.
- Human-readable style guide.

Success:

- Converter prompts can reference local PostgreSQL style.

## Step 7: Migration Planning

Deliver:

- `plan` command.
- Dependency-aware batches.
- Level-based prioritization.

Success:

- User can select a small batch for conversion.

## Step 8: Table And Simple View Conversion

Deliver:

- `convert` for level 1 tables.
- `convert` for simple views.
- Review notes.

Success:

- First generated PostgreSQL drafts are useful and inspectable.

## Step 9: Sandbox Apply With Confirmation

Deliver:

- `apply-sandbox` command.
- Exact confirmation phrase.
- Sandbox role enforcement.
- Apply logs.

Success:

- Generated SQL can be tested only in sandbox after user confirmation.

## Step 10: Validation And Error Fix Loop

Deliver:

- `validate` command.
- PostgreSQL error capture.
- Fix prompt.
- Fix candidate artifact.

Success:

- Failed conversions produce actionable next steps.

## Step 11: Procedures, Functions, Triggers

Deliver:

- Procedure/function/trigger conversion prompts.
- Level 2 support.
- Level 3 analysis-only mode.

Success:

- Complex objects are not overpromised.

## Step 12: Reporting And Lessons

Deliver:

- `report` command.
- `lessons` command.
- JSON/Markdown summaries.

Success:

- Each run leaves a useful audit trail and reusable learning.

## Deliberately Deferred

- Data migration.
- Production apply.
- CI/CD deployment.
- Performance benchmarking.
- Full behavioral equivalence framework.
- Application code changes.

