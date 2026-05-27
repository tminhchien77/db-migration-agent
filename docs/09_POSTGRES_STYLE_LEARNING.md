# PostgreSQL Style Learning

## Purpose

The PostgreSQL Style Learning Agent learns local PostgreSQL conventions from an approved sample/dev database so generated SQL feels consistent with the target team's style.

Style learning improves readability. It does not replace correctness, validation, or review.

## Allowed Input

Allowed:

- PostgreSQL sample/dev object definitions.
- Schema names approved by the user.
- Function/procedure definitions from non-sensitive environments.
- Table/index/constraint naming patterns.

Not allowed:

- Production PostgreSQL objects unless explicitly classified as non-sensitive sample/dev.
- Data rows containing business values.
- Credentials.
- Connection strings.
- Secrets in comments.

## Learned Style Dimensions

The style profile should summarize:

- Schema naming.
- Table naming.
- Column naming.
- Primary key naming.
- Foreign key naming.
- Index naming.
- Function naming.
- Procedure naming.
- Trigger function naming.
- Preferred data types.
- Identity column style.
- Timestamp conventions.
- Boolean conventions.
- UUID conventions.
- PL/pgSQL formatting.
- Error handling.
- Comment usage.

## Style Profile Output

`style_profile.json` should be machine-readable:

```json
{
  "schema_style": "lowercase_snake_case",
  "identifier_quoting": "avoid_unless_required",
  "identity_preference": "generated_by_default_as_identity",
  "timestamp_preference": "timestamp_without_time_zone",
  "uuid_generation": "gen_random_uuid",
  "function_language": "plpgsql",
  "notes": [
    "Index names use idx_<table>_<columns>",
    "Foreign keys use fk_<table>_<referenced_table>"
  ]
}
```

`style_guide.md` should be human-readable and referenced by conversion prompts.

## Style Conflict Rules

When style conflicts with conversion correctness:

- Correctness wins.
- Security policy wins.
- PostgreSQL compatibility wins.
- Style preference becomes a note.

When style examples conflict with each other:

- Prefer the most common pattern.
- Record exceptions.
- Ask for human review if the choice affects many objects.

## Refresh Policy

Style learning can be rerun when:

- New sample/dev objects are added.
- The user changes the approved schema list.
- Lessons show repeated style mismatches.

Existing conversions should not be silently rewritten after style refresh. The user should choose whether to reconvert.

