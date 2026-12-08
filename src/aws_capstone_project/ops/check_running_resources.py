"""Audit billable/idle AWS resources (Flink, SageMaker, Kinesis, ECR, CW Logs)."""

from __future__ import annotations

import argparse
import json
from typing import Any

import boto3

from aws_capstone_project.config import AWS_REGION


def audit_running_resources(region: str = AWS_REGION, prefix: str = "rcia") -> dict[str, list[str]]:
    """Return active or lingering resources across high-idle-risk AWS services."""
    flink = boto3.client("kinesisanalyticsv2", region_name=region)
    sm = boto3.client("sagemaker", region_name=region)
    kin = boto3.client("kinesis", region_name=region)
    ecr = boto3.client("ecr", region_name=region)
    logs = boto3.client("logs", region_name=region)

    flink_apps = [
        app["ApplicationName"]
        for app in flink.list_applications().get("ApplicationSummaries", [])
        if app.get("ApplicationStatus") not in {"READY", "DELETING"}
        or app["ApplicationName"].startswith(prefix)
    ]
    sm_endpoints = [
        ep["EndpointName"]
        for ep in sm.list_endpoints().get("Endpoints", [])
        if ep.get("EndpointStatus") != "Deleting"
    ]
    sm_transforms = [
        job["TransformJobName"]
        for job in sm.list_transform_jobs(StatusEquals="InProgress").get("TransformJobSummaries", [])
    ]
    kinesis_streams = [
        s for s in kin.list_streams().get("StreamNames", []) if s.startswith(prefix)
    ]
    ecr_repos = [
        r["repositoryName"]
        for r in ecr.describe_repositories().get("repositories", [])
        if r["repositoryName"].startswith(prefix)
    ]
    cw_logs = [
        lg["logGroupName"]
        for lg in logs.describe_log_groups(logGroupNamePrefix=f"/aws/{prefix}").get("logGroups", [])
    ]
    return {
        "flink_applications": flink_apps,
        "sagemaker_endpoints": sm_endpoints,
        "sagemaker_transform_jobs_in_progress": sm_transforms,
        "kinesis_streams": kinesis_streams,
        "ecr_repositories": ecr_repos,
        "cloudwatch_log_groups": cw_logs,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check for active/idle AWS resources.")
    parser.add_argument("--region", default=AWS_REGION)
    parser.add_argument("--prefix", default="rcia")
    args = parser.parse_args(argv)
    report: dict[str, Any] = audit_running_resources(region=args.region, prefix=args.prefix)
    print(json.dumps(report, indent=2))
    has_active = any(len(items) > 0 for items in report.values())
    return 1 if has_active else 0


if __name__ == "__main__":
    raise SystemExit(main())
