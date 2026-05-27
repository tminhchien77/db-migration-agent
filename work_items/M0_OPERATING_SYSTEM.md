# M0 Operating System Work Item

## Goal

Create the collaboration and governance system for building `db-migration-agent` safely over a long period.

This milestone establishes how humans and agents create issues, branch work, open PRs, review changes, hand off context, and prevent unsafe database behavior from entering the project.

## Scope

- Vibecode operating system documentation.
- Git workflow.
- Issue system.
- PR contract.
- PO contract.
- Next prompt protocol.
- Agent handoff protocol.
- Milestone roadmap.
- Definition of done.
- Review checklists.
- GitHub issue templates.
- GitHub PR template.
- Initial next work item for M1 Safety Core.

## Out Of Scope

- Application code.
- CLI implementation.
- Database connections.
- Model API integration.
- SQL conversion logic.
- Real migration execution.
- Production deployment.
- Data migration.

## Safety Constraints

- Do not connect to any database.
- Do not add credentials.
- Do not add real connection strings.
- Do not add production data rows.
- Do not create migration scripts.
- Do not create production apply workflow.

## Deliverables

- `docs/vibecode/00_OPERATING_SYSTEM.md`
- `docs/vibecode/01_GIT_WORKFLOW.md`
- `docs/vibecode/02_ISSUE_SYSTEM.md`
- `docs/vibecode/03_PR_CONTRACT.md`
- `docs/vibecode/04_PO_CONTRACT.md`
- `docs/vibecode/05_NEXT_PROMPT_PROTOCOL.md`
- `docs/vibecode/06_AGENT_HANDOFF.md`
- `docs/vibecode/07_MILESTONE_ROADMAP.md`
- `docs/vibecode/08_DEFINITION_OF_DONE.md`
- `docs/vibecode/09_REVIEW_CHECKLISTS.md`
- `.github/ISSUE_TEMPLATE/*.md`
- `.github/pull_request_template.md`
- `work_items/M1_SAFETY_CORE.md`

## Acceptance Criteria

- [ ] Project has a documented work operating model.
- [ ] Issue templates enforce scope, out-of-scope, safety constraints, acceptance criteria, verification, and next prompt.
- [ ] PR template includes safety checklist and verification section.
- [ ] PO contract defines what the PO may and may not request.
- [ ] Next prompt protocol is documented.
- [ ] Agent handoff protocol is documented.
- [ ] M1 Safety Core is defined as the next implementation milestone.
- [ ] No application code is introduced.
- [ ] No database connection or migration artifact is introduced.

## Verification

Manual verification:

```text
find docs/vibecode .github work_items -type f | sort
find . -maxdepth 3 -type f \( -name '*.py' -o -name '*.js' -o -name '*.ts' -o -name '*.go' -o -name '*.rs' \) -print
```

Expected:

- M0 docs/templates/work items exist.
- No source code files are created.

## Next Prompt

You are Product Owner Agent for db-migration-agent.

Task:
Convert M1 Safety Core into small GitHub issues.

Read first:
- docs/00_SOURCE_OF_TRUTH.md
- docs/06_SECURITY_AND_DATABASE_ACCESS_POLICY.md
- docs/vibecode/00_OPERATING_SYSTEM.md
- docs/vibecode/02_ISSUE_SYSTEM.md
- docs/vibecode/04_PO_CONTRACT.md
- work_items/M1_SAFETY_CORE.md

Constraints:
- Do not implement code.
- Do not connect to any database.
- Do not introduce production apply.
- Do not include credentials or real connection strings.
- Split work into small reviewable issues.

Deliverables:
- Issue contracts for M1.
- Recommended ordering.
- Labels for each issue.
- Next prompt for the first implementation issue.

Stop when:
- M1 is split into ready-to-implement issues with clear safety acceptance criteria.

