"""Agent package: deterministic scorer, guarded as_of tools, verifier, Bedrock converse loop."""

from aws_capstone_project.agent.bedrock_agent import (
    AgentRunOutput,
    AgentVerificationError,
    run_investigation,
)
from aws_capstone_project.agent.report import (
    render_report_json,
    render_report_markdown,
    save_report_artifacts,
)
from aws_capstone_project.agent.scorer import (
    BONFERRONI_ALPHA,
    BONFERRONI_K,
    BONFERRONI_Z_CRIT,
    calibrate_cusum_s8_dev,
    get_calibrated_cusum_params,
    newcombe_two_proportion_ci,
    run_bernoulli_cusum,
    score_run,
    wilson_ci,
)
from aws_capstone_project.agent.tools import (
    ToolContext,
    defect_rate_by_batch_and_window,
    dispatch_tool,
    get_bedrock_tool_config,
    hypothesis_scorer,
    maintenance_history,
    manual_lookup,
    propose_evidence_request,
    sensor_summaries,
)
from aws_capstone_project.agent.verifier import (
    InvestigationReport,
    TypedClaim,
    VerificationResult,
    verify_evidence_ids,
    verify_report,
    verify_typed_claims,
)

__all__ = [
    "AgentRunOutput",
    "AgentVerificationError",
    "BONFERRONI_ALPHA",
    "BONFERRONI_K",
    "BONFERRONI_Z_CRIT",
    "InvestigationReport",
    "ToolContext",
    "TypedClaim",
    "VerificationResult",
    "calibrate_cusum_s8_dev",
    "defect_rate_by_batch_and_window",
    "dispatch_tool",
    "get_bedrock_tool_config",
    "get_calibrated_cusum_params",
    "hypothesis_scorer",
    "maintenance_history",
    "manual_lookup",
    "newcombe_two_proportion_ci",
    "propose_evidence_request",
    "render_report_json",
    "render_report_markdown",
    "run_bernoulli_cusum",
    "run_investigation",
    "save_report_artifacts",
    "score_run",
    "sensor_summaries",
    "verify_evidence_ids",
    "verify_report",
    "verify_typed_claims",
    "wilson_ci",
]
