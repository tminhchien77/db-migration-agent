"""Shared project errors."""


class DbMigrationAgentError(Exception):
    """Base error for db-migration-agent."""


class ConfigValidationError(DbMigrationAgentError):
    """Raised when config or policy input violates the safety schema."""


class PolicyViolationError(DbMigrationAgentError):
    """Reserved for M1.3 operation authorization failures."""


class UnsafeOperationError(PolicyViolationError):
    """Reserved for unsafe operation refusals."""


class RedactionViolationError(DbMigrationAgentError):
    """Reserved for M1.4 redaction failures."""

