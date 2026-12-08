"""Local Python boto3 Bedrock converse() loop with strict tool validation (Phase P7)."""

from __future__ import annotations

import json
from typing import Any

import boto3

from aws_capstone_project.agent.tools import GuardedToolset
from aws_capstone_project.agent.verifier import InvestigationReport, verify_report
from aws_capstone_project.config import AWS_REGION, BEDROCK_MODELS

TOOL_CONFIG: dict[str, Any] = {
    "tools": [
        {
            "toolSpec": {
                "name": name,
                "description": desc,
                "inputSchema": {"json": schema},
            }
        }
        for name, desc, schema in [
            (
                "defect_rate_by_batch_and_window",
                "Get as_of-filtered defect rates per batch.",
                {
                    "type": "object",
                    "properties": {"run_id": {"type": "string"}, "as_of": {"type": "number"}},
                    "required": ["run_id", "as_of"],
                },
            ),
            (
                "sensor_summaries",
                "Get as_of-filtered M1 sensor channel summaries.",
                {
                    "type": "object",
                    "properties": {"run_id": {"type": "string"}, "as_of": {"type": "number"}},
                    "required": ["run_id", "as_of"],
                },
            ),
            (
                "maintenance_history",
                "Get as_of-filtered maintenance history.",
                {
                    "type": "object",
                    "properties": {"run_id": {"type": "string"}, "as_of": {"type": "number"}},
                    "required": ["run_id", "as_of"],
                },
            ),
            (
                "hypothesis_scorer",
                "Run deterministic clustered LogReg + frozen CUSUM scorer.",
                {
                    "type": "object",
                    "properties": {"run_id": {"type": "string"}, "as_of": {"type": "number"}},
                    "required": ["run_id", "as_of"],
                },
            ),
            (
                "manual_lookup",
                "Look up maintenance manual section.",
                {
                    "type": "object",
                    "properties": {
                        "section": {
                            "type": "string",
                            "enum": [
                                "M1_MACHINING",
                                "MATERIAL_BATCHES",
                                "ROUTINE_MAINTENANCE",
                                "CAM1_INSPECTION",
                            ],
                        }
                    },
                    "required": ["section"],
                },
            ),
            (
                "propose_evidence_request",
                "Log a PROPOSED-only evidence request in DynamoDB.",
                {
                    "type": "object",
                    "properties": {
                        "run_id": {"type": "string"},
                        "hypothesis": {"type": "string"},
                        "rationale": {"type": "string"},
                        "evidence_ids": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["run_id", "hypothesis", "rationale", "evidence_ids"],
                },
            ),
        ]
    ]
}


def run_investigation(
    run_id: str,
    as_of: float,
    toolset: GuardedToolset,
    model_id: str = BEDROCK_MODELS[0],
    region: str = AWS_REGION,
    bedrock_client: Any | None = None,
    max_turns: int = 8,
) -> dict[str, Any]:
    """Run local Bedrock converse() investigation loop and verify final JSON report."""
    client = bedrock_client or boto3.client("bedrock-runtime", region_name=region)
    system_prompt = (
        "You are a manufacturing quality investigator. Use ONLY the provided tools with the "
        f"exact run_id='{run_id}' and as_of={as_of}. Never claim observed causation; label claims "
        "OBSERVED, INFERRED, or HYPOTHESIS-NEEDS-EXPERIMENT with exact evidence_ids. Return ONLY "
        "valid JSON matching InvestigationReport(run_id, as_of, summary, primary_finding, claims)."
    )
    messages: list[dict[str, Any]] = [
        {
            "role": "user",
            "content": [{"text": f"Investigate run_id={run_id} as_of={as_of} and return JSON report."}],
        }
    ]

    for _ in range(max_turns):
        resp = client.converse(
            modelId=model_id,
            system=[{"text": system_prompt}],
            messages=messages,
            toolConfig=TOOL_CONFIG,
            inferenceConfig={"maxTokens": 1500, "temperature": 0.0},
        )
        msg = resp["output"]["message"]
        messages.append(msg)
        tool_uses = [c["toolUse"] for c in msg["content"] if "toolUse" in c]
        if tool_uses:
            results = []
            for tu in tool_uses:
                try:
                    out = toolset.dispatch(tu["name"], tu["input"])
                    results.append({"toolResult": {"toolUseId": tu["toolUseId"], "content": [{"json": out}]}})
                except Exception as exc:
                    results.append(
                        {
                            "toolResult": {
                                "toolUseId": tu["toolUseId"],
                                "status": "error",
                                "content": [{"text": str(exc)}],
                            }
                        }
                    )
            messages.append({"role": "user", "content": results})
            continue

        text_blocks = [c["text"] for c in msg["content"] if "text" in c]
        raw_text = "\n".join(text_blocks).strip()
        try:
            report = InvestigationReport.model_validate_json(raw_text)
            errors = verify_report(report, toolset.evidence_pool)
            if not errors:
                return {"status": "verified", "report": report.model_dump()}
            retry_msg = f"Verification errors: {errors}. Fix and return valid JSON."
        except Exception as exc:
            retry_msg = f"Schema validation error: {exc}. Return ONLY valid JSON."
        messages.append({"role": "user", "content": [{"text": retry_msg}]})

    raise RuntimeError("Bedrock investigation did not produce a verified report within max_turns")
