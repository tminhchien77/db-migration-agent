"""Migration and agent policy schemas."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from db_migration_agent.config.models import ConnectionEngine, ConnectionRole


class StrictPolicyModel(BaseModel):
    """Base policy model that rejects unknown fields."""

    model_config = ConfigDict(extra="forbid")


class ProjectPolicy(StrictPolicyModel):
    name: str
    description: str
    migration_mode: Literal["ai_assisted_workbench"]
    automatic_migration_claim_allowed: bool

    @model_validator(mode="after")
    def must_not_claim_full_automation(self) -> "ProjectPolicy":
        if self.automatic_migration_claim_allowed:
            raise ValueError("automatic_migration_claim_allowed must be false")
        return self


class ScopePolicy(StrictPolicyModel):
    source_engine: ConnectionEngine
    target_engine: ConnectionEngine
    migrate_schema_objects: bool
    migrate_data: bool
    production_apply: bool
    target_apply_allowed_roles: list[ConnectionRole]
    supported_object_types: list[str]

    @model_validator(mode="after")
    def scope_must_match_source_of_truth(self) -> "ScopePolicy":
        if self.source_engine != ConnectionEngine.SQLSERVER:
            raise ValueError("source_engine must be sqlserver")
        if self.target_engine != ConnectionEngine.POSTGRESQL:
            raise ValueError("target_engine must be postgresql")
        if not self.migrate_schema_objects:
            raise ValueError("migrate_schema_objects must be true")
        if self.migrate_data:
            raise ValueError("migrate_data must be false")
        if self.production_apply:
            raise ValueError("production_apply must be false")
        if self.target_apply_allowed_roles != [ConnectionRole.SANDBOX]:
            raise ValueError("target_apply_allowed_roles must contain only sandbox")
        return self


class SourceScanPolicy(StrictPolicyModel):
    metadata_scan: bool
    object_definition_scan: bool
    data_row_scan: bool
    include_triggers: bool
    include_functions: bool
    include_indexes: bool
    include_constraints: bool

    @model_validator(mode="after")
    def source_scan_must_not_read_rows(self) -> "SourceScanPolicy":
        if self.data_row_scan:
            raise ValueError("data_row_scan must be false")
        return self


class SandboxApplyPolicy(StrictPolicyModel):
    enabled: bool
    required_target_engine: ConnectionEngine
    required_target_role: ConnectionRole
    require_user_confirmation: bool
    confirmation_phrase: str
    allow_auto_retry: bool
    stop_batch_on_error: bool
    log_applied_statements: bool

    @model_validator(mode="after")
    def sandbox_apply_must_be_gated(self) -> "SandboxApplyPolicy":
        if self.required_target_engine != ConnectionEngine.POSTGRESQL:
            raise ValueError("sandbox apply target engine must be postgresql")
        if self.required_target_role != ConnectionRole.SANDBOX:
            raise ValueError("sandbox apply target role must be sandbox")
        if not self.require_user_confirmation:
            raise ValueError("sandbox apply must require user confirmation")
        if self.confirmation_phrase != "APPLY SANDBOX":
            raise ValueError("sandbox confirmation phrase must be APPLY SANDBOX")
        if self.allow_auto_retry:
            raise ValueError("sandbox apply auto retry must be disabled")
        return self


class ModelSafetyPolicy(StrictPolicyModel):
    send_credentials_to_model: bool
    send_connection_strings_to_model: bool
    send_production_rows_to_model: bool
    send_raw_database_dumps_to_model: bool
    require_redaction_before_model_call: bool
    abort_model_call_on_redaction_failure: bool
    allowed_model_inputs: list[str]

    @model_validator(mode="after")
    def model_safety_must_block_sensitive_inputs(self) -> "ModelSafetyPolicy":
        blocked_flags = {
            "send_credentials_to_model": self.send_credentials_to_model,
            "send_connection_strings_to_model": self.send_connection_strings_to_model,
            "send_production_rows_to_model": self.send_production_rows_to_model,
            "send_raw_database_dumps_to_model": self.send_raw_database_dumps_to_model,
        }
        enabled_blocked = [name for name, enabled in blocked_flags.items() if enabled]
        if enabled_blocked:
            raise ValueError(f"model safety flags must be false: {enabled_blocked}")
        if not self.require_redaction_before_model_call:
            raise ValueError("model calls must require redaction first")
        if not self.abort_model_call_on_redaction_failure:
            raise ValueError("model calls must abort on redaction failure")
        return self


class ComplexityLevelPolicy(StrictPolicyModel):
    name: str
    description: str


class ComplexityPolicy(StrictPolicyModel):
    levels: dict[str, ComplexityLevelPolicy]
    conservative_default: Literal["higher_level_when_uncertain"]
    level_3_requires_manual_review: bool

    @model_validator(mode="after")
    def complexity_levels_must_be_complete(self) -> "ComplexityPolicy":
        if set(self.levels) != {"1", "2", "3"}:
            raise ValueError("complexity levels must contain exactly 1, 2, and 3")
        if not self.level_3_requires_manual_review:
            raise ValueError("level 3 must require manual review")
        return self


class PlanningPolicy(StrictPolicyModel):
    prefer_small_batches: bool
    default_max_objects_per_batch: int = Field(gt=0)
    convert_level_1_first: bool
    block_level_3_auto_apply: bool
    require_review_before_apply: bool


class ReportingPolicy(StrictPolicyModel):
    formats: list[str]
    include_failed_objects: bool
    include_policy_checks: bool
    include_manual_review_items: bool
    avoid_production_ready_language: bool


class MigrationPolicy(StrictPolicyModel):
    project: ProjectPolicy
    scope: ScopePolicy
    source_scan: SourceScanPolicy
    sandbox_apply: SandboxApplyPolicy
    model_safety: ModelSafetyPolicy
    complexity: ComplexityPolicy
    planning: PlanningPolicy
    reporting: ReportingPolicy


class GlobalAgentRules(StrictPolicyModel):
    project_type: Literal["ai_assisted_migration_workbench"]
    not_auto_migration_100_percent: bool
    sandbox_only_apply: bool
    require_human_confirmation_for_sandbox_apply: bool
    do_not_hardcode_credentials: bool
    do_not_send_credentials_to_model: bool
    do_not_send_connection_strings_to_model: bool
    do_not_send_production_data_rows_to_model: bool
    codex_opencode_sensitive_database_access: bool

    @model_validator(mode="after")
    def global_rules_must_preserve_boundaries(self) -> "GlobalAgentRules":
        required_true = {
            "not_auto_migration_100_percent": self.not_auto_migration_100_percent,
            "sandbox_only_apply": self.sandbox_only_apply,
            "require_human_confirmation_for_sandbox_apply": (
                self.require_human_confirmation_for_sandbox_apply
            ),
            "do_not_hardcode_credentials": self.do_not_hardcode_credentials,
            "do_not_send_credentials_to_model": self.do_not_send_credentials_to_model,
            "do_not_send_connection_strings_to_model": (
                self.do_not_send_connection_strings_to_model
            ),
            "do_not_send_production_data_rows_to_model": (
                self.do_not_send_production_data_rows_to_model
            ),
        }
        missing = [name for name, value in required_true.items() if not value]
        if missing:
            raise ValueError(f"required safety flags must be true: {missing}")
        if self.codex_opencode_sensitive_database_access:
            raise ValueError("Codex/OpenCode sensitive database access must be false")
        return self


class AgentDefinition(StrictPolicyModel):
    purpose: str
    allowed_operations: list[str]
    disallowed_operations: list[str]
    outputs: list[str]


class ModelCallPolicy(StrictPolicyModel):
    require_template_id: bool
    require_input_artifact_refs: bool
    require_output_artifact_refs: bool
    require_redaction_status: bool
    store_raw_prompt_after_redaction_only: bool
    abort_on_detected_secret: bool

    @model_validator(mode="after")
    def model_call_policy_must_require_auditability(self) -> "ModelCallPolicy":
        values = self.model_dump()
        disabled = [name for name, value in values.items() if not value]
        if disabled:
            raise ValueError(f"model call policy flags must be true: {disabled}")
        return self


class AuditLogPolicy(StrictPolicyModel):
    event_log: str
    model_call_log: str
    policy_check_log: str
    append_only_logs: list[str]


class AgentPolicy(StrictPolicyModel):
    global_rules: GlobalAgentRules
    agents: dict[str, AgentDefinition]
    model_call_policy: ModelCallPolicy
    logging: AuditLogPolicy

    @field_validator("agents", mode="after")
    @classmethod
    def agents_must_not_be_empty(
        cls, value: dict[str, AgentDefinition]
    ) -> dict[str, AgentDefinition]:
        if not value:
            raise ValueError("at least one agent policy is required")
        return value

