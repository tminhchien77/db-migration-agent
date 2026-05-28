"""Canonical operation names for policy authorization."""

from enum import StrEnum


class Operation(StrEnum):
    """Sensitive operations that must be authorized by the policy layer."""

    CONNECTION_TEST = "connection_test"
    METADATA_SCAN = "metadata_scan"
    OBJECT_DEFINITION_SCAN = "object_definition_scan"
    STYLE_LEARNING = "style_learning"
    SANDBOX_APPLY = "sandbox_apply"
    VALIDATION = "validation"
    DATA_ROW_SCAN = "data_row_scan"
    PRODUCTION_WRITE = "production_write"
    MODEL_CALL = "model_call"

