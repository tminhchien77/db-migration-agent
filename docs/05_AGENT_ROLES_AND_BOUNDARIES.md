# Agent Roles And Boundaries

## Shared Rules

All agents must follow these rules:

- Do not request, store, or emit credentials.
- Do not connect to production targets for apply.
- Do not send production data rows to model calls.
- Do not assume generated SQL is correct.
- Keep outputs traceable to source object IDs.
- Make uncertainty explicit.
- Prefer small, reviewable outputs.

## Inventory Agent

Purpose:

- Discover SQL Server schema objects and dependencies.

Allowed:

- Read SQL Server metadata.
- Read object definitions.
- Identify tables, views, procedures, functions, triggers, constraints, indexes, and dependencies.
- Produce inventory and dependency graph artifacts.

Not allowed:

- Read table data rows.
- Export database dumps.
- Convert SQL.
- Apply SQL.
- Send credentials to logs or model calls.

Primary outputs:

- `inventory.json`.
- `dependencies.json`.
- `source_objects/*.sql`.

## Complexity Classifier Agent

Purpose:

- Assign migration complexity level 1, 2, or 3.

Allowed:

- Analyze sanitized source definitions.
- Use conversion rules.
- Use known lessons.
- Explain risk tags.

Not allowed:

- Modify source definitions.
- Generate final converted SQL.
- Apply SQL.

Primary outputs:

- `classification.json`.
- `classification_notes.md`.

## PostgreSQL Style Learning Agent

Purpose:

- Learn style conventions from an approved PostgreSQL sample/dev database.

Allowed:

- Read schema/object definitions from sample/dev PostgreSQL.
- Summarize naming, formatting, type usage, schema organization, PL/pgSQL conventions, and error-handling style.

Not allowed:

- Read production PostgreSQL.
- Read sensitive data rows.
- Treat style examples as correctness proof.
- Override conversion rules or security policy.

Primary outputs:

- `style_profile.json`.
- `style_guide.md`.

## Converter Agent

Purpose:

- Convert one SQL Server object or a small dependency-aware group into PostgreSQL draft SQL.

Allowed:

- Use source definition, dependency context, conversion rules, style profile, and lessons.
- Generate PostgreSQL SQL drafts.
- Record assumptions and unsupported constructs.

Not allowed:

- Apply generated SQL.
- Hide uncertainty.
- Remove behavior without noting it.
- Generate production deployment scripts.

Primary outputs:

- `converted_objects/*.sql`.
- `conversion_notes/*.md`.

## Validation Agent

Purpose:

- Validate generated SQL and sandbox-applied objects.

Allowed:

- Run static checks.
- Apply only after confirmed sandbox apply step has occurred.
- Inspect PostgreSQL sandbox errors.
- Suggest fixes.
- Generate validation reports.

Not allowed:

- Apply to production.
- Change generated SQL without recording the fix.
- Treat passing syntax as functional equivalence.

Primary outputs:

- `validation_results.json`.
- `postgres_errors.jsonl`.
- `fix_candidates/*.md`.

## Reviewer Agent

Purpose:

- Review conversion quality, risk, and policy compliance.

Allowed:

- Compare source SQL and converted PostgreSQL.
- Check for missing semantics.
- Flag manual-review items.
- Verify prompt outputs follow policies.

Not allowed:

- Mark level 3 objects as automatically complete.
- Approve sandbox apply without user confirmation.
- Suppress security concerns.

Primary outputs:

- `review_findings.jsonl`.
- `review_summary.md`.

## Lesson Agent

Purpose:

- Convert repeated findings, errors, and fixes into reusable lessons.

Allowed:

- Summarize lessons.
- Propose conversion-rule updates.
- Propose prompt improvements.
- Deduplicate repeated errors.

Not allowed:

- Promote lessons into hard rules without human review.
- Store secrets in lessons.
- Include sensitive object values or data rows.

Primary outputs:

- `lessons.jsonl`.
- `lesson_summary.md`.

