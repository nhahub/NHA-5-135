"""P7 local Bedrock Runtime converse() agent with Pydantic tool loop & verifier retries."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import boto3
from pydantic import ValidationError

from aws_capstone_project.agent.report import render_report_json, save_report_artifacts
from aws_capstone_project.agent.tools import (
    ToolContext,
    dispatch_tool,
    get_bedrock_tool_config,
)
from aws_capstone_project.agent.verifier import (
    InvestigationReport,
    VerificationResult,
    verify_report,
)
from aws_capstone_project.config import (
    AWS_REGION,
    DEFAULT_BEDROCK_MODEL,
    DEFAULT_ENV,
    bucket_name,
    format_utc_iso,
)
from aws_capstone_project.lakehouse.athena_lakehouse import (
    AthenaBackend,
    LakehouseBackend,
    LocalDuckDBBackend,
)
from aws_capstone_project.lakehouse.ddb_store import DynamoDBStateStore, StateStore
from aws_capstone_project.ops.p0_check_bedrock import resolve_inference_profile_id

_JSON_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*\})\s*```", re.DOTALL)


class AgentVerificationError(RuntimeError):
    """Raised when the Bedrock agent fails schema or verifier checks after max_retries."""


@dataclass(frozen=True)
class AgentRunOutput:
    report: InvestigationReport
    verification: VerificationResult
    resolved_model_id: str
    evidence_pool: dict[str, dict[str, Any]]
    turns_used: int
    retries_used: int


def _build_system_prompt(run_id: str, as_of: float) -> str:
    return (
        "You are a manufacturing defect causal-evidence investigator. "
        f"You are investigating run_id='{run_id}' strictly as_of={as_of:.6f} ({format_utc_iso(as_of)}).\n\n"
        "Non-negotiable rules:\n"
        "1. NEVER compute statistics yourself and NEVER write SQL. Use the provided tools.\n"
        "2. Always call `defect_rate_by_batch_and_window`, `sensor_summaries`, `maintenance_history`, "
        "`hypothesis_scorer`, and `manual_lookup` before synthesizing conclusions.\n"
        "3. Every claim in your final JSON report MUST cite >=1 exact `evidence_id` returned by tools.\n"
        "4. Claim types MUST be one of: `OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`.\n"
        "   - NEVER mark a causal claim blaming `batch` or `maintenance` as `OBSERVED`.\n"
        "   - NEVER claim an experiment was already executed or approved.\n"
        "   - Whenever `status == 'cause_ranked'`, include a `HYPOTHESIS-NEEDS-EXPERIMENT` claim "
        "(explicitly noting `parts_since_maintenance` confounding) and call `propose_evidence_request`.\n"
        "5. Respond ONLY with a valid JSON object matching the InvestigationReport schema:\n"
        "   {run_id, as_of, status, top_ranked_factor, summary, claims: "
        "[{claim_id, claim_type, statement, evidence_ids}], ranked_hypotheses, "
        "proposed_evidence_requests, limitations}."
    )


def _extract_json_payload(text: str) -> dict[str, Any]:
    stripped = text.strip()
    fence = _JSON_FENCE_RE.search(stripped)
    candidate = fence.group(1).strip() if fence else stripped
    decoder = json.JSONDecoder()
    for idx, ch in enumerate(candidate):
        if ch != "{":
            continue
        try:
            parsed, _ = decoder.raw_decode(candidate, idx)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            continue
    raise ValueError("Agent response JSON must contain a valid top-level JSON object.")


def run_investigation(
    *,
    run_id: str,
    as_of: float,
    lakehouse_backend: LakehouseBackend,
    state_backend: StateStore,
    model_id: str = DEFAULT_BEDROCK_MODEL,
    region: str = AWS_REGION,
    bedrock_client: Any | None = None,
    runtime_client: Any | None = None,
    manual_text: str | None = None,
    manual_path: Path | None = None,
    manual_s3_bucket: str | None = None,
    s3_client: Any | None = None,
    max_turns: int = 12,
    max_retries: int = 3,
) -> AgentRunOutput:
    """Execute guarded Bedrock Runtime converse() loop with schema & verifier retries."""
    ctrl_client = bedrock_client if bedrock_client is not None else boto3.client("bedrock", region_name=region)
    rt_client = runtime_client if runtime_client is not None else boto3.client("bedrock-runtime", region_name=region)

    resolved_model_id = resolve_inference_profile_id(ctrl_client, model_id)
    ctx = ToolContext(
        run_id=run_id,
        as_of=float(as_of),
        lakehouse_backend=lakehouse_backend,
        state_backend=state_backend,
        manual_text=manual_text,
        manual_path=manual_path,
        manual_s3_bucket=manual_s3_bucket,
        s3_client=s3_client,
    )

    tool_config = get_bedrock_tool_config()
    system_prompt = _build_system_prompt(run_id, float(as_of))
    messages: list[dict[str, Any]] = [
        {
            "role": "user",
            "content": [
                {
                    "text": (
                        f"Investigate run_id={run_id} as_of={float(as_of):.6f} "
                        f"({format_utc_iso(float(as_of))}). Gather evidence with tools, "
                        "run hypothesis_scorer, and return the verified InvestigationReport JSON."
                    )
                }
            ],
        }
    ]

    retries_used = 0
    turns_used = 0
    last_errors: list[str] = []

    for _ in range(max_turns):
        turns_used += 1
        response = rt_client.converse(
            modelId=resolved_model_id,
            system=[{"text": system_prompt}],
            messages=messages,
            toolConfig=tool_config,
            inferenceConfig={"maxTokens": 4096, "temperature": 0.0},
        )
        assistant_msg = response.get("output", {}).get("message", {})
        content_blocks = assistant_msg.get("content", [])
        messages.append({"role": "assistant", "content": content_blocks})

        tool_uses = [
            block["toolUse"]
            for block in content_blocks
            if isinstance(block, dict) and "toolUse" in block
        ]

        if tool_uses:
            tool_result_blocks: list[dict[str, Any]] = []
            for tu in tool_uses:
                tu_id = tu["toolUseId"]
                tu_name = tu["name"]
                tu_input = tu.get("input", {})
                try:
                    result = dispatch_tool(tu_name, tu_input, ctx)
                    tool_result_blocks.append(
                        {
                            "toolResult": {
                                "toolUseId": tu_id,
                                "status": "success",
                                "content": [{"json": result}],
                            }
                        }
                    )
                except (ValidationError, ValueError, Exception) as exc:
                    retries_used += 1
                    err_msg = f"Tool '{tu_name}' validation/execution error: {exc}"
                    last_errors = [err_msg]
                    tool_result_blocks.append(
                        {
                            "toolResult": {
                                "toolUseId": tu_id,
                                "status": "error",
                                "content": [{"text": err_msg}],
                            }
                        }
                    )
            messages.append({"role": "user", "content": tool_result_blocks})
            if retries_used > max_retries:
                raise AgentVerificationError(
                    f"Exceeded max_retries={max_retries} during tool validation: {last_errors}"
                )
            continue

        # No toolUse -> parse & verify final JSON report
        text_parts = [
            block.get("text", "")
            for block in content_blocks
            if isinstance(block, dict) and "text" in block
        ]
        raw_text = "\n".join(text_parts).strip()

        try:
            payload = _extract_json_payload(raw_text)
            report = InvestigationReport.model_validate(payload)
            if report.run_id != run_id:
                raise ValueError(
                    f"Report run_id={report.run_id!r} does not match requested {run_id!r}."
                )
            if abs(float(report.as_of) - float(as_of)) > 1e-6:
                raise ValueError(
                    f"Report as_of={report.as_of} does not match requested {float(as_of)}."
                )
            verification = verify_report(
                report,
                ctx.evidence_pool,
                scorer_result=ctx.last_scorer_result,
            )
            if verification.passed:
                return AgentRunOutput(
                    report=report,
                    verification=verification,
                    resolved_model_id=resolved_model_id,
                    evidence_pool=dict(ctx.evidence_pool),
                    turns_used=turns_used,
                    retries_used=retries_used,
                )
            last_errors = list(verification.errors)
        except (json.JSONDecodeError, ValidationError, ValueError) as exc:
            last_errors = [f"Schema/JSON error: {exc}"]

        retries_used += 1
        if retries_used > max_retries:
            raise AgentVerificationError(
                f"Report verification failed after max_retries={max_retries}: {last_errors}"
            )

        feedback = (
            "Your draft report failed validation/verification. Fix ALL of the following issues "
            "and return ONLY valid InvestigationReport JSON:\n- "
            + "\n- ".join(last_errors)
        )
        messages.append({"role": "user", "content": [{"text": feedback}]})

    raise AgentVerificationError(
        f"Exceeded max_turns={max_turns} without a verified report. Last errors: {last_errors}"
    )


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="bedrock_agent",
        description="Run guarded Bedrock Converse causal-evidence investigation.",
    )
    parser.add_argument("--run-id", required=True, help="Run ID to investigate.")
    parser.add_argument("--as-of", type=float, required=True, help="Temporal as_of epoch seconds.")
    parser.add_argument(
        "--model",
        default=DEFAULT_BEDROCK_MODEL,
        help=f"Bedrock model/inference profile ID (default: {DEFAULT_BEDROCK_MODEL}).",
    )
    parser.add_argument("--env", default=DEFAULT_ENV, help="Environment name (default: dev).")
    parser.add_argument("--region", default=AWS_REGION, help="AWS region (default: us-east-1).")
    parser.add_argument(
        "--local-dir",
        type=Path,
        default=None,
        help="Optional local lakehouse root directory (uses LocalDuckDBBackend when provided).",
    )
    parser.add_argument("--output-dir", type=Path, default=None, help="Directory to save JSON/MD reports.")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    if args.local_dir is not None:
        from aws_capstone_project.lakehouse.ddb_store import InMemoryStateStore

        lake_backend: LakehouseBackend = LocalDuckDBBackend(args.local_dir)
        state_backend: StateStore = InMemoryStateStore()
        manual_bucket = None
        s3_client = None
    else:
        sts = boto3.client("sts", region_name=args.region)
        account_id = sts.get_caller_identity()["Account"]
        bkt = bucket_name(args.env, account_id)
        lake_backend = AthenaBackend(bucket=bkt, env=args.env, region=args.region)
        state_backend = DynamoDBStateStore(env=args.env, region=args.region)
        manual_bucket = bkt
        s3_client = boto3.client("s3", region_name=args.region)

    out = run_investigation(
        run_id=args.run_id,
        as_of=args.as_of,
        lakehouse_backend=lake_backend,
        state_backend=state_backend,
        model_id=args.model,
        region=args.region,
        manual_s3_bucket=manual_bucket,
        s3_client=s3_client,
    )
    if args.output_dir is not None:
        save_report_artifacts(out.report, args.output_dir, verification=out.verification)
    print(render_report_json(out.report, verification=out.verification))
    return 0


if __name__ == "__main__":
    sys.exit(main())
