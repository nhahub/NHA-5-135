"""Verify Amazon Bedrock Anthropic model access in us-east-1 via converse()."""

from __future__ import annotations

import argparse
import json
from typing import Any

import boto3

from aws_capstone_project.config import AWS_REGION, BEDROCK_MODELS


def check_bedrock_models(
    region: str = AWS_REGION,
    models: tuple[str, ...] = BEDROCK_MODELS,
    client: Any | None = None,
) -> dict[str, dict[str, str]]:
    """Send a minimal converse() probe to each configured Bedrock model ID."""
    runtime = client or boto3.client("bedrock-runtime", region_name=region)
    results: dict[str, dict[str, str]] = {}
    for model_id in models:
        try:
            resp = runtime.converse(
                modelId=model_id,
                messages=[{"role": "user", "content": [{"text": "Reply with OK."}]}],
                inferenceConfig={"maxTokens": 8, "temperature": 0.0},
            )
            text = resp["output"]["message"]["content"][0]["text"].strip()
            results[model_id] = {"status": "ok", "reply": text}
        except Exception as exc:  # pragma: no cover - runtime AWS failure path
            results[model_id] = {"status": "error", "error": str(exc)}
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Bedrock model access.")
    parser.add_argument("--region", default=AWS_REGION)
    args = parser.parse_args(argv)
    results = check_bedrock_models(region=args.region)
    print(json.dumps(results, indent=2))
    ok = any(item["status"] == "ok" for item in results.values())
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
