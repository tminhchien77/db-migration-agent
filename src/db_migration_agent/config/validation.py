"""Config-specific safety validation helpers."""

import re
from collections.abc import Iterable, Mapping
from typing import Any

from db_migration_agent.core.errors import ConfigValidationError

FORBIDDEN_RAW_SECRET_KEYS = {
    "password",
    "passwd",
    "pwd",
    "connection_string",
    "conn_string",
}

_ASSIGNMENT_CREDENTIAL_RE = re.compile(
    r"(?i)(password|pwd|token|access[_-]?token|secret)\s*="
)
_URL_WITH_CREDENTIALS_RE = re.compile(r"(?i)^[a-z][a-z0-9+.-]*://[^/\s:@]+:[^@\s]+@")


def assert_no_raw_secrets(data: Any) -> None:
    """Reject raw secret-bearing fields before schema validation."""

    violations = list(find_raw_secret_violations(data))
    if violations:
        joined = "; ".join(violations)
        raise ConfigValidationError(f"unsafe raw secret value in config: {joined}")


def find_raw_secret_violations(data: Any, path: str = "$") -> Iterable[str]:
    """Yield path-level violations for raw secret fields."""

    if isinstance(data, Mapping):
        for raw_key, value in data.items():
            key = str(raw_key)
            normalized_key = key.lower().replace("-", "_")
            child_path = f"{path}.{key}"

            if normalized_key in FORBIDDEN_RAW_SECRET_KEYS:
                yield f"{child_path} uses forbidden raw secret field {key!r}"

            if normalized_key == "dsn" and isinstance(value, str) and contains_credentials(value):
                yield f"{child_path} contains credentials"

            yield from find_raw_secret_violations(value, child_path)
    elif isinstance(data, list):
        for index, value in enumerate(data):
            yield from find_raw_secret_violations(value, f"{path}[{index}]")


def contains_credentials(value: str) -> bool:
    """Detect common credential-bearing connection strings."""

    return bool(_ASSIGNMENT_CREDENTIAL_RE.search(value) or _URL_WITH_CREDENTIALS_RE.search(value))

