"""YAML config and policy loaders."""

from pathlib import Path
from typing import Any, TypeVar

import yaml
from pydantic import BaseModel, ValidationError

from db_migration_agent.config.models import ConnectionsConfig
from db_migration_agent.config.validation import assert_no_raw_secrets
from db_migration_agent.core.errors import ConfigValidationError
from db_migration_agent.policy.models import AgentPolicy, MigrationPolicy

ModelT = TypeVar("ModelT", bound=BaseModel)


def load_connections_config(path: str | Path) -> ConnectionsConfig:
    """Load and validate a connections config file."""

    return _load_model(path, ConnectionsConfig)


def load_migration_policy(path: str | Path) -> MigrationPolicy:
    """Load and validate a migration policy file."""

    return _load_model(path, MigrationPolicy)


def load_agent_policy(path: str | Path) -> AgentPolicy:
    """Load and validate an agent policy file."""

    return _load_model(path, AgentPolicy)


def _load_model(path: str | Path, model_type: type[ModelT]) -> ModelT:
    data = _load_yaml_mapping(path)
    assert_no_raw_secrets(data)
    try:
        return model_type.model_validate(data)
    except ValidationError as exc:
        raise ConfigValidationError(f"invalid {model_type.__name__} at {path}: {exc}") from exc


def _load_yaml_mapping(path: str | Path) -> dict[str, Any]:
    resolved_path = Path(path)
    try:
        with resolved_path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)
    except OSError as exc:
        raise ConfigValidationError(f"unable to read config file {resolved_path}: {exc}") from exc
    except yaml.YAMLError as exc:
        raise ConfigValidationError(f"invalid YAML in {resolved_path}: {exc}") from exc

    if data is None:
        raise ConfigValidationError(f"config file {resolved_path} is empty")
    if not isinstance(data, dict):
        raise ConfigValidationError(f"config file {resolved_path} must contain a mapping")
    return data

