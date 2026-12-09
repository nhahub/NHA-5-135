"""P0 Bedrock inference profile resolver and converse() smoke check."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from typing import Any

import boto3
from botocore.exceptions import ClientError

from aws_capstone_project.config import (
    AWS_REGION,
    DEFAULT_BEDROCK_MODEL,
    SONNET_BEDROCK_MODEL,
)


def resolve_inference_profile_id(bedrock_client: Any, requested_id: str) -> str:
    """Resolve a requested Bedrock model/profile ID via list_inference_profiles()."""
    if bedrock_client is None:
        return requested_id

    summaries: list[dict[str, Any]] = []
    try:
        next_token: str | None = None
        while True:
            kwargs: dict[str, Any] = {}
            if next_token:
                kwargs["nextToken"] = next_token
            resp = bedrock_client.list_inference_profiles(**kwargs)
            summaries.extend(resp.get("inferenceProfileSummaries", []))
            next_token = resp.get("nextToken")
            if not next_token:
                break
    except (ClientError, AttributeError, Exception):
        return requested_id

    for summary in summaries:
        if summary.get("inferenceProfileId") == requested_id:
            return requested_id

    active_candidates: list[str] = []
    fallback_candidates: list[str] = []
    for summary in summaries:
        profile_id = str(summary.get("inferenceProfileId", ""))
        if not profile_id:
            continue
        if profile_id.startswith(requested_id) or requested_id in profile_id:
            if str(summary.get("status", "ACTIVE")).upper() == "ACTIVE":
                active_candidates.append(profile_id)
            else:
                fallback_candidates.append(profile_id)

    if active_candidates:
        return sorted(active_candidates)[0]
    if fallback_candidates:
        return sorted(fallback_candidates)[0]
    return requested_id


def check_bedrock_models(
    *,
    models: Sequence[str] | None = None,
    region: str = AWS_REGION,
    bedrock_client: Any | None = None,
    runtime_client: Any | None = None,
) -> dict[str, Any]:
    """Verify Bedrock model availability via resolve_inference_profile_id + converse()."""
    target_models = list(models or (DEFAULT_BEDROCK_MODEL, SONNET_BEDROCK_MODEL))
    ctrl = bedrock_client or boto3.client("bedrock", region_name=region)
    rt = runtime_client or boto3.client("bedrock-runtime", region_name=region)

    results: list[dict[str, Any]] = []
    all_passed = True

    for requested in target_models:
        resolved = resolve_inference_profile_id(ctrl, requested)
        try:
            resp = rt.converse(
                modelId=resolved,
                messages=[{"role": "user", "content": [{"text": "Reply with OK."}]}],
                inferenceConfig={"maxTokens": 16, "temperature": 0.0},
            )
            content_blocks = resp.get("output", {}).get("message", {}).get("content", [])
            text = " ".join(
                block.get("text", "") for block in content_blocks if isinstance(block, dict)
            ).strip()
            results.append(
                {
                    "requested_model": requested,
                    "resolved_model": resolved,
                    "passed": True,
                    "response_text": text,
                    "error": None,
                }
            )
        except Exception as exc:
            all_passed = False
            results.append(
                {
                    "requested_model": requested,
                    "resolved_model": resolved,
                    "passed": False,
                    "response_text": None,
                    "error": str(exc),
                }
            )

    return {
        "region": region,
        "all_passed": all_passed,
        "results": results,
    }


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="p0_check_bedrock",
        description="Verify Amazon Bedrock inference profiles and converse() connectivity.",
    )
    parser.add_argument("--region", default=AWS_REGION, help="AWS region (default: us-east-1).")
    parser.add_argument(
        "--models",
        nargs="+",
        default=[DEFAULT_BEDROCK_MODEL, SONNET_BEDROCK_MODEL],
        help="Bedrock model/inference-profile IDs to verify.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    report = check_bedrock_models(models=args.models, region=args.region)
    print(json.dumps(report, indent=2))
    return 0 if report["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
