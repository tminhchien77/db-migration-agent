"""Connection config schemas."""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class ConnectionEngine(StrEnum):
    """Supported database engines for connection profiles."""

    SQLSERVER = "sqlserver"
    POSTGRESQL = "postgresql"


class ConnectionRole(StrEnum):
    """Supported connection roles."""

    SOURCE = "source"
    SANDBOX = "sandbox"
    SAMPLE_DEV = "sample_dev"


class StrictModel(BaseModel):
    """Base model that rejects unknown config fields."""

    model_config = ConfigDict(extra="forbid")


class ConnectionProfile(StrictModel):
    """A named connection profile with env-var-only secret references."""

    engine: ConnectionEngine
    role: ConnectionRole
    description: str
    host_env: str
    port_env: str
    database_env: str
    username_env: str
    password_env: str
    encrypt: bool | None = None
    trust_server_certificate: bool | None = None
    sslmode_env: str | None = None
    allowed_operations: list[str] = Field(default_factory=list)
    disallowed_operations: list[str] = Field(default_factory=list)

    @field_validator(
        "host_env",
        "port_env",
        "database_env",
        "username_env",
        "password_env",
        "sslmode_env",
        mode="after",
    )
    @classmethod
    def env_var_names_must_be_non_empty(cls, value: str | None) -> str | None:
        if value is None:
            return value
        if not value.strip():
            raise ValueError("environment variable reference must be non-empty")
        if "=" in value or ";" in value:
            raise ValueError("environment variable reference must not contain raw assignments")
        return value

    @field_validator("allowed_operations", "disallowed_operations", mode="after")
    @classmethod
    def operation_names_must_be_non_empty(cls, values: list[str]) -> list[str]:
        for value in values:
            if not value.strip():
                raise ValueError("operation names must be non-empty")
        return values

    @model_validator(mode="after")
    def role_engine_combination_must_be_safe(self) -> "ConnectionProfile":
        expected_engine_by_role = {
            ConnectionRole.SOURCE: ConnectionEngine.SQLSERVER,
            ConnectionRole.SANDBOX: ConnectionEngine.POSTGRESQL,
            ConnectionRole.SAMPLE_DEV: ConnectionEngine.POSTGRESQL,
        }
        expected_engine = expected_engine_by_role[self.role]
        if self.engine != expected_engine:
            raise ValueError(
                f"role {self.role.value!r} requires engine {expected_engine.value!r}"
            )
        return self


class ConnectionDefaults(StrictModel):
    """Default connection behavior."""

    command_timeout_seconds: int = Field(gt=0)
    connect_timeout_seconds: int = Field(gt=0)
    print_sanitized_connection_identity: bool
    log_credentials: bool
    scan_data_rows: bool

    @model_validator(mode="after")
    def defaults_must_preserve_safety(self) -> "ConnectionDefaults":
        if self.log_credentials:
            raise ValueError("log_credentials must be false")
        if self.scan_data_rows:
            raise ValueError("scan_data_rows must be false")
        return self


class ConnectionsConfig(StrictModel):
    """Top-level connections config."""

    connections: dict[str, ConnectionProfile]
    defaults: ConnectionDefaults

    @field_validator("connections", mode="after")
    @classmethod
    def connections_must_not_be_empty(
        cls, value: dict[str, ConnectionProfile]
    ) -> dict[str, ConnectionProfile]:
        if not value:
            raise ValueError("at least one connection profile is required")
        return value


ConfigModel = ConnectionsConfig
ConfigData = dict[str, Any]

