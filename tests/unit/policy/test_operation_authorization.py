from pathlib import Path
from types import SimpleNamespace

import pytest

from db_migration_agent.config import load_migration_policy
from db_migration_agent.config.models import ConnectionEngine, ConnectionProfile, ConnectionRole
from db_migration_agent.core.errors import PolicyViolationError, UnsafeOperationError
from db_migration_agent.policy import Operation, authorize_operation, is_operation_allowed

REPO_ROOT = Path(__file__).resolve().parents[3]

MATRIX_OPERATIONS = [
    Operation.CONNECTION_TEST,
    Operation.METADATA_SCAN,
    Operation.OBJECT_DEFINITION_SCAN,
    Operation.STYLE_LEARNING,
    Operation.SANDBOX_APPLY,
    Operation.VALIDATION,
    Operation.DATA_ROW_SCAN,
    Operation.PRODUCTION_WRITE,
]

PROFILES = {
    "sqlserver_source": ConnectionProfile(
        engine=ConnectionEngine.SQLSERVER,
        role=ConnectionRole.SOURCE,
        description="Synthetic SQL Server source profile.",
        host_env="SQLSERVER_SOURCE_HOST",
        port_env="SQLSERVER_SOURCE_PORT",
        database_env="SQLSERVER_SOURCE_DATABASE",
        username_env="SQLSERVER_SOURCE_USERNAME",
        password_env="SQLSERVER_SOURCE_PASSWORD",
        allowed_operations=[
            Operation.CONNECTION_TEST.value,
            Operation.METADATA_SCAN.value,
            Operation.OBJECT_DEFINITION_SCAN.value,
        ],
        disallowed_operations=[
            Operation.DATA_ROW_SCAN.value,
            Operation.PRODUCTION_WRITE.value,
        ],
    ),
    "postgres_sandbox": ConnectionProfile(
        engine=ConnectionEngine.POSTGRESQL,
        role=ConnectionRole.SANDBOX,
        description="Synthetic PostgreSQL sandbox profile.",
        host_env="POSTGRES_SANDBOX_HOST",
        port_env="POSTGRES_SANDBOX_PORT",
        database_env="POSTGRES_SANDBOX_DATABASE",
        username_env="POSTGRES_SANDBOX_USERNAME",
        password_env="POSTGRES_SANDBOX_PASSWORD",
        sslmode_env="POSTGRES_SANDBOX_SSLMODE",
        allowed_operations=[
            Operation.CONNECTION_TEST.value,
            Operation.SANDBOX_APPLY.value,
            Operation.VALIDATION.value,
        ],
        disallowed_operations=[
            Operation.DATA_ROW_SCAN.value,
            Operation.PRODUCTION_WRITE.value,
        ],
    ),
    "postgres_sample": ConnectionProfile(
        engine=ConnectionEngine.POSTGRESQL,
        role=ConnectionRole.SAMPLE_DEV,
        description="Synthetic PostgreSQL sample/dev profile.",
        host_env="POSTGRES_SAMPLE_HOST",
        port_env="POSTGRES_SAMPLE_PORT",
        database_env="POSTGRES_SAMPLE_DATABASE",
        username_env="POSTGRES_SAMPLE_USERNAME",
        password_env="POSTGRES_SAMPLE_PASSWORD",
        sslmode_env="POSTGRES_SAMPLE_SSLMODE",
        allowed_operations=[
            Operation.CONNECTION_TEST.value,
            Operation.STYLE_LEARNING.value,
        ],
        disallowed_operations=[
            Operation.DATA_ROW_SCAN.value,
            Operation.PRODUCTION_WRITE.value,
            Operation.SANDBOX_APPLY.value,
        ],
    ),
}

EXPECTED_AUTHORIZATION = {
    Operation.CONNECTION_TEST: {
        "sqlserver_source": True,
        "postgres_sandbox": True,
        "postgres_sample": True,
    },
    Operation.METADATA_SCAN: {
        "sqlserver_source": True,
        "postgres_sandbox": False,
        "postgres_sample": False,
    },
    Operation.OBJECT_DEFINITION_SCAN: {
        "sqlserver_source": True,
        "postgres_sandbox": False,
        "postgres_sample": False,
    },
    Operation.STYLE_LEARNING: {
        "sqlserver_source": False,
        "postgres_sandbox": False,
        "postgres_sample": True,
    },
    Operation.SANDBOX_APPLY: {
        "sqlserver_source": False,
        "postgres_sandbox": True,
        "postgres_sample": False,
    },
    Operation.VALIDATION: {
        "sqlserver_source": False,
        "postgres_sandbox": True,
        "postgres_sample": False,
    },
    Operation.DATA_ROW_SCAN: {
        "sqlserver_source": False,
        "postgres_sandbox": False,
        "postgres_sample": False,
    },
    Operation.PRODUCTION_WRITE: {
        "sqlserver_source": False,
        "postgres_sandbox": False,
        "postgres_sample": False,
    },
}


@pytest.fixture(scope="module")
def migration_policy():
    return load_migration_policy(REPO_ROOT / "configs/migration_policy.yaml")


@pytest.mark.parametrize(
    ("operation", "profile_name", "expected_allowed"),
    [
        (operation, profile_name, expected_allowed)
        for operation, expectations in EXPECTED_AUTHORIZATION.items()
        for profile_name, expected_allowed in expectations.items()
    ],
)
def test_authorization_matrix(operation, profile_name, expected_allowed, migration_policy) -> None:
    profile = PROFILES[profile_name]

    decision = is_operation_allowed(
        operation,
        profile,
        migration_policy,
        profile_name=profile_name,
    )

    assert decision.operation == operation.value
    assert decision.profile_engine == profile.engine.value
    assert decision.profile_role == profile.role.value
    assert decision.allowed is expected_allowed

    if expected_allowed:
        authorized = authorize_operation(
            operation,
            profile,
            migration_policy,
            profile_name=profile_name,
        )
        assert authorized.allowed is True
    else:
        with pytest.raises(PolicyViolationError, match=operation.value):
            authorize_operation(
                operation,
                profile,
                migration_policy,
                profile_name=profile_name,
            )


def test_required_matrix_lists_every_required_operation() -> None:
    assert set(EXPECTED_AUTHORIZATION) == set(MATRIX_OPERATIONS)
    assert all(
        set(expectations) == set(PROFILES) for expectations in EXPECTED_AUTHORIZATION.values()
    )


@pytest.mark.parametrize("profile_name", ["sqlserver_source", "postgres_sample"])
def test_sandbox_apply_denies_non_sandbox_profiles(profile_name, migration_policy) -> None:
    with pytest.raises(UnsafeOperationError, match="sandbox_apply"):
        authorize_operation(
            Operation.SANDBOX_APPLY,
            PROFILES[profile_name],
            migration_policy,
            profile_name=profile_name,
        )


@pytest.mark.parametrize("profile", PROFILES.values())
def test_model_call_is_denied_for_connection_profiles(profile, migration_policy) -> None:
    decision = is_operation_allowed(Operation.MODEL_CALL, profile, migration_policy)

    assert decision.allowed is False
    assert "model calls" in decision.reason


def test_unknown_operation_is_denied_by_default(migration_policy) -> None:
    profile = PROFILES["sqlserver_source"]

    decision = is_operation_allowed("drop_database", profile, migration_policy)

    assert decision.allowed is False
    assert "unknown operation" in decision.reason
    with pytest.raises(UnsafeOperationError, match="unknown operation"):
        authorize_operation("drop_database", profile, migration_policy)


def test_unknown_role_is_denied_by_default(migration_policy) -> None:
    profile = SimpleNamespace(
        engine="postgresql",
        role="production",
        allowed_operations=[Operation.CONNECTION_TEST.value],
        disallowed_operations=[],
    )

    decision = is_operation_allowed(Operation.CONNECTION_TEST, profile, migration_policy)

    assert decision.allowed is False
    assert "unknown profile role" in decision.reason
    with pytest.raises(UnsafeOperationError, match="unknown profile role"):
        authorize_operation(Operation.CONNECTION_TEST, profile, migration_policy)


def test_profile_disallow_list_can_only_restrict_matrix_allowance(migration_policy) -> None:
    profile = ConnectionProfile(
        engine=ConnectionEngine.POSTGRESQL,
        role=ConnectionRole.SANDBOX,
        description="Sandbox profile that locally disables validation.",
        host_env="POSTGRES_SANDBOX_HOST",
        port_env="POSTGRES_SANDBOX_PORT",
        database_env="POSTGRES_SANDBOX_DATABASE",
        username_env="POSTGRES_SANDBOX_USERNAME",
        password_env="POSTGRES_SANDBOX_PASSWORD",
        allowed_operations=[
            Operation.CONNECTION_TEST.value,
            Operation.SANDBOX_APPLY.value,
            Operation.VALIDATION.value,
        ],
        disallowed_operations=[Operation.VALIDATION.value],
    )

    decision = is_operation_allowed(Operation.VALIDATION, profile, migration_policy)

    assert decision.allowed is False
    assert "explicitly disallows" in decision.reason
