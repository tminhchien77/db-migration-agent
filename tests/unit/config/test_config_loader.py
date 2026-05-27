from pathlib import Path
from textwrap import dedent

import pytest

from db_migration_agent.config import (
    load_agent_policy,
    load_connections_config,
    load_migration_policy,
)
from db_migration_agent.config.models import ConnectionEngine, ConnectionRole
from db_migration_agent.core.errors import ConfigValidationError

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_loads_committed_example_configs() -> None:
    connections = load_connections_config(REPO_ROOT / "configs/connections.example.yaml")
    migration_policy = load_migration_policy(REPO_ROOT / "configs/migration_policy.yaml")
    agent_policy = load_agent_policy(REPO_ROOT / "configs/agent_policy.yaml")

    assert connections.connections["sqlserver_source"].engine == ConnectionEngine.SQLSERVER
    assert connections.connections["postgres_sandbox"].role == ConnectionRole.SANDBOX
    assert migration_policy.scope.migrate_data is False
    assert migration_policy.sandbox_apply.confirmation_phrase == "APPLY SANDBOX"
    assert agent_policy.global_rules.sandbox_only_apply is True


def test_rejects_raw_password_field(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          unsafe:
            engine: sqlserver
            role: source
            description: Unsafe profile
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password: plain-text-secret
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="password"):
        load_connections_config(config_path)


def test_rejects_raw_connection_string_field(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          unsafe:
            engine: sqlserver
            role: source
            description: Unsafe profile
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
            connection_string: Server=local;User Id=sa;Password=secret
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="connection_string"):
        load_connections_config(config_path)


def test_rejects_credential_bearing_dsn(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          unsafe:
            engine: postgresql
            role: sandbox
            description: Unsafe profile
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
            dsn: postgresql://user:secret@localhost/db
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="dsn"):
        load_connections_config(config_path)


def test_rejects_unknown_engine(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          invalid:
            engine: mysql
            role: source
            description: Invalid engine
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="engine"):
        load_connections_config(config_path)


def test_rejects_unknown_role(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          invalid:
            engine: postgresql
            role: production
            description: Invalid role
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="role"):
        load_connections_config(config_path)


def test_rejects_unknown_safety_relevant_field(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          invalid:
            engine: sqlserver
            role: source
            description: Unknown field
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
            token_env: TOKEN
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="token_env"):
        load_connections_config(config_path)


def test_rejects_incompatible_role_engine_combination(tmp_path: Path) -> None:
    config_path = _write_connections_config(
        tmp_path,
        """
        connections:
          invalid:
            engine: sqlserver
            role: sandbox
            description: Invalid role engine combination
            host_env: HOST
            port_env: PORT
            database_env: DATABASE
            username_env: USERNAME
            password_env: PASSWORD
        defaults:
          command_timeout_seconds: 60
          connect_timeout_seconds: 15
          print_sanitized_connection_identity: true
          log_credentials: false
          scan_data_rows: false
        """,
    )

    with pytest.raises(ConfigValidationError, match="requires engine"):
        load_connections_config(config_path)


def _write_connections_config(tmp_path: Path, content: str) -> Path:
    path = tmp_path / "connections.yaml"
    path.write_text(dedent(content), encoding="utf-8")
    return path
