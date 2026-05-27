# Next Prompt Protocol

## Purpose

Vibecoding works only when each agent leaves the next agent a precise runway.

The `Next Prompt` section is mandatory for issues, work items, and PRs with follow-up work.

## Why This Matters

Without next prompts, future agents may:

- Re-read too much context.
- Repeat completed work.
- Expand scope.
- Skip safety constraints.
- Implement database access too early.
- Forget sandbox-only apply.

## Required Structure

Use this structure:

```md
## Next Prompt

You are {{role}} for db-migration-agent.

Task:
{{specific_task}}

Read first:
- {{file_1}}
- {{file_2}}

Constraints:
- {{constraint_1}}
- {{constraint_2}}

Deliverables:
- {{deliverable_1}}
- {{deliverable_2}}

Verification:
- {{verification_step_1}}
- {{verification_step_2}}

Stop when:
- {{stop_condition}}
```

## Role Choices

Common roles:

- Product Owner Agent.
- Migration Tool Architect Agent.
- Safety Core Implementation Agent.
- CLI Implementation Agent.
- Policy Reviewer Agent.
- Prompt Runtime Agent.
- Scanner Agent.
- Converter Agent.
- Validation Agent.
- Documentation Agent.

## Good Next Prompt Example

```md
## Next Prompt

You are Safety Core Implementation Agent for db-migration-agent.

Task:
Implement config loading and policy validation only.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- configs/migration_policy.yaml
- configs/agent_policy.yaml

Constraints:
- Do not connect to any database.
- Do not implement scanner.
- Do not implement converter.
- Do not hardcode credentials.
- Reject raw password fields in config.

Deliverables:
- Config schema loader.
- Policy validator.
- Unit tests for sandbox-only and secret-blocking rules.
- Short docs note.

Verification:
- Run test suite.
- Show negative tests for unsafe config.

Stop when:
- Policy tests pass.
- No database connection code exists.
```

## Bad Next Prompt Example

```md
Build the migration tool.
```

This is too broad and unsafe.

## Prompt Handoff Rules

- Include exact files to read first.
- Repeat safety constraints even if they exist elsewhere.
- State what not to implement.
- Provide a stop condition.
- Prefer one role per prompt.
- Do not ask the next agent to connect to real databases unless the milestone explicitly allows it.

