# PO Daily Workflow

## Purpose

This document is the daily entrypoint for the Product Owner working with Codex, OpenCode, or multiple implementation/review agents.

The goal is to avoid vague prompts such as "what should we do next?" and replace them with a repeatable decision loop:

```text
orient -> choose one work unit -> implement -> verify -> handoff -> next prompt
```

Use this document before asking an agent to implement non-trivial work.

## Daily Operating Loop

### Step 1: Orient

Purpose:

- Understand current milestone, repo state, active issue, and uncommitted work.
- Decide whether the next action is planning, implementation, review, or cleanup.

Read first:

- `docs/00_SOURCE_OF_TRUTH.md`
- `docs/vibecode/00_OPERATING_SYSTEM.md`
- `docs/vibecode/07_MILESTONE_ROADMAP.md`
- Current milestone file in `work_items/`
- Current issue file in `work_items/issues/`, if one is active

Expected agent output:

- Current phase and active issue.
- Git state summary.
- Safety posture.
- Candidate next actions ranked by priority.
- One recommended next action.
- Exact next prompt to run.

### Step 2: Select One Work Unit

Purpose:

- Convert a recommendation into one scoped work unit.
- Prevent broad implementation prompts.

Decision rule:

- If no ready issue exists, create or refine an issue contract.
- If a ready issue exists and no implementation is in progress, start that issue only.
- If code changed, verify or review before opening another implementation task.
- If scope drift is detected, create a follow-up issue instead of expanding the current task.

Reference:

- `docs/vibecode/02_ISSUE_SYSTEM.md`
- `docs/vibecode/04_PO_CONTRACT.md`

### Step 3: Run The Right Agent

Purpose:

- Use one role per prompt.
- Make the agent read only the necessary context.

Role selection:

| Situation | Agent role |
| --- | --- |
| Need the next issue | Product Owner Agent |
| Need architecture or boundaries | Migration Tool Architect Agent |
| Need M1 safety implementation | Safety Core Implementation Agent |
| Need policy/security review | Policy Reviewer Agent |
| Need prompt/runtime work | Prompt Runtime Agent |
| Need scanner work | Scanner Agent |
| Need conversion work | Converter Agent |
| Need validation work | Validation Agent |
| Need docs cleanup | Documentation Agent |

Reference:

- `docs/vibecode/06_AGENT_HANDOFF.md`

### Step 4: Verify Before Moving On

Purpose:

- Confirm the work satisfies the issue contract.
- Prevent partially completed work from becoming the next agent's starting point.

Read first:

- `docs/vibecode/08_DEFINITION_OF_DONE.md`
- `docs/vibecode/09_REVIEW_CHECKLISTS.md`
- Current issue file

Expected output:

- Verification commands run.
- Tests or checks not run, with reason.
- Changed files.
- Remaining risks.
- Follow-up issue candidates.

### Step 5: Create Handoff And Next Prompt

Purpose:

- Leave the next agent a precise runway.

Every completed task must end with:

- Agent handoff.
- Next prompt when follow-up work remains.

Reference:

- `docs/vibecode/05_NEXT_PROMPT_PROTOCOL.md`
- `docs/vibecode/06_AGENT_HANDOFF.md`

## Prompt Contract

Every PO-to-agent prompt should use this contract.

```md
# Prompt: {{short_name}}

Role:
{{one_agent_role}}

Purpose:
{{why_this_prompt_exists}}

Scope:
- {{in_scope_item_1}}
- {{in_scope_item_2}}

Out of scope:
- {{out_of_scope_item_1}}
- {{out_of_scope_item_2}}

Read first:
- {{doc_or_issue_path_1}}
- {{doc_or_issue_path_2}}

Current context:
- Milestone: {{milestone}}
- Active issue: {{issue_path_or_none}}
- Branch/status: {{branch_or_git_status_summary}}

Constraints:
- Preserve `docs/00_SOURCE_OF_TRUTH.md`.
- Do not hardcode credentials.
- Do not include production data rows.
- Do not connect to a database unless the issue explicitly allows it.
- Do not call a model API unless the issue explicitly allows it.
- Do not broaden scope; create follow-up items instead.

Deliverables:
- {{deliverable_1}}
- {{deliverable_2}}

Verification:
- {{verification_step_1}}
- {{verification_step_2}}

Output format:
- Status summary.
- Files changed or reviewed.
- Verification evidence.
- Risks and follow-ups.
- Next prompt.

Stop when:
- {{stop_condition}}
```

## Daily Prompt Templates

### 1. Daily Orientation Prompt

Use this at the start of each work session.

```md
# Prompt: Daily Orientation

Role:
Product Owner Agent.

Purpose:
Decide the next highest-value action for `db-migration-agent` without editing code.

Scope:
- Inspect repository status.
- Identify current milestone and active issue.
- Compare current work against the vibecode operating system.
- Recommend one next action and provide the exact next prompt.

Out of scope:
- Do not edit files.
- Do not implement code.
- Do not create commits.
- Do not open database or model access.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/07_MILESTONE_ROADMAP.md
- docs/vibecode/10_PO_DAILY_WORKFLOW.md
- work_items/M1_SAFETY_CORE.md
- work_items/issues/M1_3_OPERATION_AUTHORIZATION.md

Current context:
- Milestone: M1 Safety Core.
- Active issue: work_items/issues/M1_3_OPERATION_AUTHORIZATION.md
- Branch/status: inspect with `git status --short`.

Constraints:
- Preserve sandbox-only and no-secrets policy.
- Treat uncommitted code as in-progress work.
- Prefer finishing or verifying active work before opening new scope.
- If the active issue appears complete, recommend verification/review before next implementation.

Deliverables:
- Current state summary.
- Active work diagnosis.
- Ranked next actions, maximum 5.
- One recommended action.
- Exact next prompt for the recommended action.

Verification:
- Run `git status --short`.
- Inspect the active issue and relevant docs.

Output format:
- `Current State`
- `Decision`
- `Ranked Next Actions`
- `Recommended Next Prompt`
- `Why This Is Next`

Stop when:
- PO can copy one concrete next prompt into a new agent session.
```

### 2. Issue Contract Prompt

Use this when the next task is not ready.

```md
# Prompt: Create Issue Contract

Role:
Product Owner Agent.

Purpose:
Create one ready-to-implement issue contract.

Scope:
- Create or refine one issue only.
- Include labels, scope, out-of-scope, safety constraints, acceptance criteria, verification, dependencies, and next prompt.

Out of scope:
- Do not implement code.
- Do not edit unrelated issues.
- Do not combine multiple subsystems in one issue.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/02_ISSUE_SYSTEM.md
- docs/vibecode/04_PO_CONTRACT.md
- docs/vibecode/05_NEXT_PROMPT_PROTOCOL.md
- docs/vibecode/07_MILESTONE_ROADMAP.md
- work_items/{{current_milestone_file}}

Current context:
- Milestone: {{milestone}}
- Candidate task: {{task_name}}
- Dependencies: {{dependencies}}

Constraints:
- The issue must be small enough for one PR.
- Database-touching and model-touching work must not be mixed.
- Unknown risk means the issue is not ready.

Deliverables:
- One issue file or issue body.
- Complete `Next Prompt` section for the implementation/review agent.

Verification:
- Check issue readiness against `docs/vibecode/02_ISSUE_SYSTEM.md`.

Output format:
- Issue contract in Markdown.
- Readiness notes.
- Next prompt.

Stop when:
- The issue can be copied directly into `work_items/issues/` or GitHub.
```

### 3. Implementation Prompt

Use this only after a ready issue exists.

```md
# Prompt: Implement Scoped Issue

Role:
{{implementation_agent_role}}.

Purpose:
Implement exactly one ready issue.

Scope:
- Implement only the deliverables listed in the active issue.
- Add or update tests required by the issue.
- Update docs only when required by the issue.

Out of scope:
- Do not implement follow-up milestones.
- Do not add database access unless explicitly allowed.
- Do not add model API calls unless explicitly allowed.
- Do not refactor unrelated files.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/08_DEFINITION_OF_DONE.md
- {{active_issue_path}}

Current context:
- Milestone: {{milestone}}
- Active issue: {{active_issue_path}}
- Existing changes: inspect with `git status --short`.

Constraints:
- Respect all issue safety constraints.
- Deny unsafe operations by default.
- If extra work is discovered, record a follow-up instead of expanding scope.

Deliverables:
- Code/docs changes required by the issue.
- Focused tests.
- Verification evidence.
- Agent handoff.
- Next prompt.

Verification:
- Run the issue's verification plan.
- Run the smallest broader test set justified by the changed files.

Output format:
- Summary.
- Changed files.
- Verification.
- Risks/follow-ups.
- Next prompt.

Stop when:
- Acceptance criteria pass or a blocker is documented with evidence.
```

### 4. Review Prompt

Use this after implementation or before merge.

```md
# Prompt: Review Scoped Change

Role:
Policy Reviewer Agent.

Purpose:
Review the current changes for bugs, scope drift, and safety violations.

Scope:
- Review changed files only, plus referenced policy docs and active issue.
- Prioritize correctness, safety, missing tests, and behavioral regressions.

Out of scope:
- Do not rewrite implementation unless explicitly asked after review.
- Do not review unrelated dirty files unless they affect the active issue.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/03_PR_CONTRACT.md
- docs/vibecode/08_DEFINITION_OF_DONE.md
- docs/vibecode/09_REVIEW_CHECKLISTS.md
- {{active_issue_path}}

Current context:
- Milestone: {{milestone}}
- Active issue: {{active_issue_path}}
- Changed files: inspect with `git status --short`.

Constraints:
- Block credentials, production data rows, production apply, missing sandbox confirmation, and model calls without redaction.
- Treat database-touching changes as high risk.

Deliverables:
- Findings ordered by severity.
- File/line references.
- Missing verification.
- Merge blocker status.
- Follow-up recommendations.

Verification:
- Inspect diff.
- Run or evaluate relevant tests if needed.

Output format:
- `Findings`
- `Open Questions`
- `Verification`
- `Merge Blockers`
- `Next Prompt`

Stop when:
- PO can decide fix, approve, or split follow-up work.
```

### 5. Handoff Prompt

Use this when ending a session or passing to another agent.

```md
# Prompt: Create Agent Handoff

Role:
Documentation Agent.

Purpose:
Summarize the current work so the next agent can continue without guessing.

Scope:
- Summarize current issue, changed files, verification, known risks, and next action.
- Produce a copy-ready next prompt.

Out of scope:
- Do not implement new code.
- Do not hide blockers.
- Do not remove or rewrite unrelated work.

Read first:
- docs/vibecode/05_NEXT_PROMPT_PROTOCOL.md
- docs/vibecode/06_AGENT_HANDOFF.md
- {{active_issue_path}}

Current context:
- Milestone: {{milestone}}
- Active issue: {{active_issue_path}}
- Changed files: inspect with `git status --short`.

Constraints:
- Never include credentials, tokens, connection strings, or production rows.
- Be explicit about incomplete verification.

Deliverables:
- `Agent Handoff` section.
- `Next Prompt` section.

Verification:
- Confirm changed files and test commands from the current session.

Output format:
- Completed.
- Changed files.
- Verification.
- Known risks.
- Follow-up.
- Next prompt.

Stop when:
- Another agent can continue the exact next step safely.
```

## Current Recommended Next Prompt

After this docs-only workflow cleanup is split from the M1.3 implementation branch, use this prompt to continue the M1.3 PR handoff without pulling docs workflow changes into the implementation PR.

```md
# Prompt: Continue M1.3 PR Handoff

Role:
Handoff/Git Agent.

Purpose:
Finalize or refresh the M1.3 Operation Authorization PR handoff after confirming docs workflow changes are split into their own docs-only PR.

Scope:
- Inspect the M1.3 branch and PR.
- Confirm the M1.3 PR contains only operation authorization files.
- Re-run the M1.3 verification commands if needed.
- Update the PR handoff notes with current commit, files, checks, and residual risks.

Out of scope:
- Do not implement M1.4 redaction.
- Do not add database connectors.
- Do not add CLI database commands.
- Do not call a model API.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/03_PR_CONTRACT.md
- docs/vibecode/08_DEFINITION_OF_DONE.md
- work_items/M1_SAFETY_CORE.md
- work_items/issues/M1_3_OPERATION_AUTHORIZATION.md

Current context:
- Milestone: M1 Safety Core.
- Active issue: work_items/issues/M1_3_OPERATION_AUTHORIZATION.md
- Latest commit: `3719db9 policy: add operation authorization`
- M1.3 PR: inspect current GitHub PR state.
- M1.3 implementation files in latest commit:
  - src/db_migration_agent/policy/__init__.py
  - src/db_migration_agent/policy/authorization.py
  - src/db_migration_agent/policy/operations.py
  - tests/unit/policy/

Constraints:
- No database access.
- No scanner.
- No converter.
- No sandbox apply execution.
- No model runtime.
- Unknown operations and unknown roles must be denied by default.

Deliverables:
- M1.3 PR status.
- Scoped file list.
- Verification evidence.
- Merge blocker status.
- Exact next prompt for M1.4 issue planning or PR review follow-up.

Verification:
- Run `git status --short --branch --untracked-files=all`.
- Run `git show --stat --oneline --name-only HEAD`.
- Run `.venv/bin/python -m pytest tests/unit/policy`.
- Run `.venv/bin/python -m pytest tests/unit/config tests/unit/policy`.
- Check no DB/model runtime files were added.
- Confirm docs workflow files are not included in the M1.3 PR.

Output format:
- `PR Status`
- `Scoped Files`
- `Verification`
- `Merge Blockers`
- `Recommended Next Prompt`

Stop when:
- PO knows whether to finalize the M1.3 PR, split docs work, or open M1.4.
```

## PO Decision Rules

- One prompt should have one role.
- One implementation prompt should map to one issue.
- One issue should fit one reviewable PR.
- No prompt should rely on memory when a file path can be linked.
- No prompt should say "continue" without naming the active issue and stop condition.
- Every answer to "what next?" must include a copy-ready next prompt.
- Every implementation answer must include verification and handoff.
- Every follow-up must be captured as an issue candidate or next prompt.
