# Prompt Engineering Rules

## Purpose

Prompts should keep model behavior aligned with project policy.

Every prompt must remind the model that this is an AI-assisted migration workbench, not a fully automatic migration system.

## Required Prompt Guardrails

Every conversion or analysis prompt must include:

- Current object type.
- Source object SQL or sanitized definition.
- Relevant dependencies.
- PostgreSQL target style profile.
- Conversion rules.
- Security constraints.
- Request for assumptions.
- Request for unsupported constructs.
- Request to avoid production apply instructions.

## Model Must Never Receive

- Credentials.
- Connection strings.
- Tokens.
- Private keys.
- Production data rows.
- Raw database dumps.
- Sensitive business examples.

## Model Output Requirements

Model output should include:

- Converted SQL when requested.
- Explanation of important changes.
- Assumptions.
- Unsupported constructs.
- Review checklist.
- Validation suggestions.

For level 3 objects, model output should favor analysis and migration strategy over pretending a complete conversion is safe.

## Prompt Style

Prompts should be:

- Specific.
- Artifact-oriented.
- Role-aware.
- Conservative.
- Explicit about sandbox-only apply.

Avoid:

- "Convert everything automatically."
- "Assume behavior is equivalent."
- "Ignore edge cases."
- "Generate production deployment script."
- "Use this connection string."

## Prompt Inputs

Use references when possible:

```text
Source SQL artifact: inventory/source_objects/dbo.Customer.sql
Style profile: style/style_profile.json
Lessons: lessons/lessons.jsonl
```

The orchestrator may expand references into sanitized prompt text.

## Prompt Output Format

Prefer structured sections:

```text
## Converted SQL
...

## Assumptions
...

## Unsupported Or Risky Constructs
...

## Review Checklist
...

## Validation Suggestions
...
```

For machine-readable steps, use JSON with a clear schema.

## Redaction Check

Before every model call, record:

- Prompt template ID.
- Redaction status.
- Whether credentials were detected.
- Whether row-like sample data was removed.
- Input artifact refs.

If redaction fails, do not call the model.

