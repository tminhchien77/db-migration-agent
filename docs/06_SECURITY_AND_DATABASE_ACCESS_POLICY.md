# Security And Database Access Policy

## Core Security Rule

Credentials, connection strings, secret values, access tokens, private keys, and production data rows must never be sent to the model.

This rule applies to:

- Prompts.
- Logs.
- Reports.
- Lessons.
- Error summaries.
- Debug output.
- Test fixtures.

## Database Categories

### SQL Server Source

Allowed use:

- Metadata scan.
- Object definition extraction.
- Dependency discovery.

Disallowed use:

- Data row extraction.
- Credential logging.
- Model access to connection details.
- Direct Codex/OpenCode access to sensitive databases.

### PostgreSQL Sandbox

Allowed use:

- Apply generated PostgreSQL SQL after explicit user confirmation.
- Validate converted objects.
- Capture sanitized PostgreSQL errors.

Disallowed use:

- Treating sandbox as production.
- Applying without confirmation.
- Storing sandbox credentials in repo files.

### PostgreSQL Sample/Dev

Allowed use:

- Style learning from approved schemas and object definitions.

Disallowed use:

- Reading production data.
- Treating sample/dev style as a replacement for validation.
- Sending rows with sensitive values to the model.

### Production PostgreSQL

Production target apply is out of scope.

The CLI must refuse commands that attempt production apply.

## Secret Handling

Connection profiles may reference environment variables or local secret stores.

Example:

```yaml
password_env: SQLSERVER_SOURCE_PASSWORD
```

Do not store:

- Raw password values.
- Full connection strings containing secrets.
- Tokens.
- Certificate private keys.

## Prompt Redaction

Before a model call, the orchestrator must:

- Remove connection strings.
- Remove credential-like values.
- Remove comments containing secrets.
- Remove sample data rows.
- Replace sensitive literals when needed.
- Record that redaction checks ran.

## Logging Redaction

Logs may contain:

- Command name.
- Run ID.
- Object ID.
- Object type.
- Sanitized SQL snippets.
- Error code.
- Error class.
- Sanitized error message.

Logs must not contain:

- Passwords.
- Full DSNs.
- Tokens.
- Private keys.
- Production row values.

## Apply Policy

The only allowed apply target is PostgreSQL sandbox.

Required checks before apply:

- Target profile has `role: sandbox`.
- Target engine is PostgreSQL.
- Run has converted SQL artifacts.
- User confirmed using the configured confirmation phrase.
- Confirmation is logged.

If any check fails, the apply command must stop.

## Codex/OpenCode Boundary

Codex/OpenCode may:

- Create and edit project files.
- Implement the CLI tool.
- Write tests.
- Review code.
- Create documentation.

Codex/OpenCode must not:

- Connect directly to sensitive SQL Server or PostgreSQL databases.
- Inspect production credentials.
- Run ad hoc database commands against sensitive environments.

