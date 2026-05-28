"""Centralized operation authorization for connection profiles."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from db_migration_agent.config.models import ConnectionEngine, ConnectionRole
from db_migration_agent.core.errors import UnsafeOperationError
from db_migration_agent.policy.models import MigrationPolicy
from db_migration_agent.policy.operations import Operation


class AuthorizationProfile(Protocol):
    """Minimal connection profile surface required for authorization."""

    engine: ConnectionEngine | str
    role: ConnectionRole | str
    allowed_operations: Sequence[str]
    disallowed_operations: Sequence[str]


@dataclass(frozen=True, slots=True)
class AuthorizationDecision:
    """Result of a policy authorization check."""

    allowed: bool
    operation: str
    profile_engine: str
    profile_role: str
    reason: str
    profile_name: str | None = None


AUTHORIZATION_MATRIX: dict[tuple[ConnectionEngine, ConnectionRole], frozenset[Operation]] = {
    (ConnectionEngine.SQLSERVER, ConnectionRole.SOURCE): frozenset(
        {
            Operation.CONNECTION_TEST,
            Operation.METADATA_SCAN,
            Operation.OBJECT_DEFINITION_SCAN,
        }
    ),
    (ConnectionEngine.POSTGRESQL, ConnectionRole.SANDBOX): frozenset(
        {
            Operation.CONNECTION_TEST,
            Operation.SANDBOX_APPLY,
            Operation.VALIDATION,
        }
    ),
    (ConnectionEngine.POSTGRESQL, ConnectionRole.SAMPLE_DEV): frozenset(
        {
            Operation.CONNECTION_TEST,
            Operation.STYLE_LEARNING,
        }
    ),
}

ALWAYS_DENIED_OPERATIONS = frozenset(
    {
        Operation.DATA_ROW_SCAN,
        Operation.PRODUCTION_WRITE,
        Operation.MODEL_CALL,
    }
)


def authorize_operation(
    operation: Operation | str,
    profile: AuthorizationProfile,
    policy: MigrationPolicy,
    *,
    profile_name: str | None = None,
) -> AuthorizationDecision:
    """Authorize an operation or raise a policy violation."""

    decision = is_operation_allowed(
        operation,
        profile,
        policy,
        profile_name=profile_name,
    )
    if not decision.allowed:
        raise UnsafeOperationError(_format_policy_violation(decision))
    return decision


def is_operation_allowed(
    operation: Operation | str,
    profile: AuthorizationProfile,
    policy: MigrationPolicy,
    *,
    profile_name: str | None = None,
) -> AuthorizationDecision:
    """Return a decision for an operation/profile/policy combination."""

    parsed_operation, operation_name = _parse_operation(operation)
    engine, engine_name = _parse_engine(profile.engine)
    role, role_name = _parse_role(profile.role)

    if parsed_operation is None:
        return _deny(
            operation_name,
            engine_name,
            role_name,
            f"unknown operation {operation_name!r}",
            profile_name=profile_name,
        )
    if engine is None:
        return _deny(
            operation_name,
            engine_name,
            role_name,
            f"unknown profile engine {engine_name!r}",
            profile_name=profile_name,
        )
    if role is None:
        return _deny(
            operation_name,
            engine_name,
            role_name,
            f"unknown profile role {role_name!r}",
            profile_name=profile_name,
        )

    policy_denial = _deny_by_global_policy(parsed_operation, engine, role, policy)
    if policy_denial is not None:
        return _deny(
            operation_name,
            engine.value,
            role.value,
            policy_denial,
            profile_name=profile_name,
        )

    allowed_operations = AUTHORIZATION_MATRIX.get((engine, role))
    if allowed_operations is None:
        return _deny(
            operation_name,
            engine.value,
            role.value,
            f"profile engine {engine.value!r} with role {role.value!r} is not authorized",
            profile_name=profile_name,
        )
    if parsed_operation not in allowed_operations:
        return _deny(
            operation_name,
            engine.value,
            role.value,
            (
                f"operation {operation_name!r} is not authorized for "
                f"{engine.value!r} profile role {role.value!r}"
            ),
            profile_name=profile_name,
        )

    profile_denial = _deny_by_profile_lists(parsed_operation, profile)
    if profile_denial is not None:
        return _deny(
            operation_name,
            engine.value,
            role.value,
            profile_denial,
            profile_name=profile_name,
        )

    return AuthorizationDecision(
        allowed=True,
        operation=operation_name,
        profile_engine=engine.value,
        profile_role=role.value,
        reason="operation authorized by migration policy",
        profile_name=profile_name,
    )


def _deny_by_global_policy(
    operation: Operation,
    engine: ConnectionEngine,
    role: ConnectionRole,
    policy: MigrationPolicy,
) -> str | None:
    if operation == Operation.DATA_ROW_SCAN:
        return "data row scanning is prohibited by security policy"
    if operation == Operation.PRODUCTION_WRITE:
        return "production writes are out of scope and prohibited"
    if operation == Operation.MODEL_CALL:
        return "model calls are not authorized as connection-profile operations"
    if operation == Operation.METADATA_SCAN and not policy.source_scan.metadata_scan:
        return "metadata scanning is disabled by migration policy"
    if (
        operation == Operation.OBJECT_DEFINITION_SCAN
        and not policy.source_scan.object_definition_scan
    ):
        return "object definition scanning is disabled by migration policy"
    if operation == Operation.SANDBOX_APPLY:
        if not policy.sandbox_apply.enabled:
            return "sandbox apply is disabled by migration policy"
        if engine != policy.sandbox_apply.required_target_engine:
            return "sandbox apply requires a PostgreSQL target profile"
        if role != policy.sandbox_apply.required_target_role:
            return "sandbox apply requires a sandbox target profile"
        if role not in policy.scope.target_apply_allowed_roles:
            return "target role is not allowed to apply generated SQL"
        if not policy.sandbox_apply.require_user_confirmation:
            return "sandbox apply requires explicit user confirmation"
    return None


def _deny_by_profile_lists(
    operation: Operation,
    profile: AuthorizationProfile,
) -> str | None:
    allowed_operations = _profile_operation_names(profile, "allowed_operations")
    disallowed_operations = _profile_operation_names(profile, "disallowed_operations")

    if operation.value in disallowed_operations:
        return f"profile explicitly disallows operation {operation.value!r}"
    if allowed_operations and operation.value not in allowed_operations:
        return f"profile does not explicitly allow operation {operation.value!r}"
    return None


def _profile_operation_names(profile: AuthorizationProfile, attribute: str) -> set[str]:
    values = getattr(profile, attribute, ())
    return {str(value) for value in values}


def _parse_operation(value: Operation | str) -> tuple[Operation | None, str]:
    name = value.value if isinstance(value, Operation) else str(value)
    try:
        return Operation(name), name
    except ValueError:
        return None, name


def _parse_engine(value: ConnectionEngine | str) -> tuple[ConnectionEngine | None, str]:
    name = value.value if isinstance(value, ConnectionEngine) else str(value)
    try:
        return ConnectionEngine(name), name
    except ValueError:
        return None, name


def _parse_role(value: ConnectionRole | str) -> tuple[ConnectionRole | None, str]:
    name = value.value if isinstance(value, ConnectionRole) else str(value)
    try:
        return ConnectionRole(name), name
    except ValueError:
        return None, name


def _deny(
    operation: str,
    engine: str,
    role: str,
    reason: str,
    *,
    profile_name: str | None,
) -> AuthorizationDecision:
    return AuthorizationDecision(
        allowed=False,
        operation=operation,
        profile_engine=engine,
        profile_role=role,
        reason=reason,
        profile_name=profile_name,
    )


def _format_policy_violation(decision: AuthorizationDecision) -> str:
    profile = f" profile {decision.profile_name!r}" if decision.profile_name else ""
    return (
        f"policy violation:{profile} operation {decision.operation!r} is denied "
        f"for engine {decision.profile_engine!r} role {decision.profile_role!r}: "
        f"{decision.reason}"
    )

