# Failure Handling Playbook

## Principle

Failures are expected. The tool should make failures visible, safe, and useful.

Never hide a failure to make a migration report look cleaner.

## Failure Categories

### Config Failure

Examples:

- Missing profile.
- Missing environment variable.
- Invalid target role.
- Unsupported engine.

Action:

- Stop command.
- Print sanitized error.
- Log `policy_checks`.
- Do not connect if required settings are invalid.

### Connection Failure

Examples:

- Cannot reach SQL Server.
- Cannot reach PostgreSQL sandbox.
- Authentication failure.

Action:

- Print sanitized error.
- Do not print credentials.
- Suggest checking local config/environment.
- Log connection profile name only.

### Scan Failure

Examples:

- Permission denied on metadata view.
- Object definition unavailable.
- Unsupported object type.

Action:

- Continue scanning other objects when safe.
- Mark object as scan failed.
- Include failure in report.

### Classification Failure

Examples:

- Source SQL too large for one model call.
- Ambiguous object type.
- Missing dependency context.

Action:

- Mark object as unclassified or level 3.
- Record reason.
- Continue with other objects.

### Conversion Failure

Examples:

- Model cannot produce valid SQL.
- Unsupported SQL Server feature.
- Prompt input too large.

Action:

- Record failed conversion.
- Produce analysis notes if possible.
- Mark object for manual review.

### Sandbox Apply Failure

Examples:

- Syntax error.
- Missing dependency.
- Type mismatch.
- Permission issue in sandbox.

Action:

- Stop current object or batch according to policy.
- Capture sanitized PostgreSQL error.
- Do not retry automatically unless policy allows.
- Generate fix candidate.

### Validation Failure

Examples:

- Object missing after apply.
- Metadata mismatch.
- Function compile issue.
- View cannot be resolved.

Action:

- Record validation failure.
- Attach error refs.
- Send sanitized context to fix prompt if allowed.

### Policy Failure

Examples:

- Attempt to apply to non-sandbox target.
- Credential detected in prompt.
- Production data row detected.

Action:

- Stop immediately.
- Log policy failure.
- Do not call model.
- Do not apply SQL.

## Retry Rules

Retries are allowed for:

- Transient connection test failures.
- Model call timeouts.
- Static validation after regenerated SQL.

Retries are not automatic for:

- Sandbox apply.
- Level 3 conversion.
- Policy failure.

## Reporting Failures

Reports must include:

- Failed object IDs.
- Failure stage.
- Sanitized reason.
- Next recommended action.
- Whether human review is required.

## Escalation To Human

Escalate when:

- Object is level 3.
- Conversion changes behavior.
- Error cannot be fixed by syntax translation.
- Procedure requires redesign.
- Trigger has multi-row semantic risk.
- Policy blocks the requested operation.

