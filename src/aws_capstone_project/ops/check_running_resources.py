"""Audit and teardown active/billable AWS resources to maintain $0 idle spend."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from typing import Any

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

from aws_capstone_project.config import AWS_REGION, DEFAULT_ENV

_ACTIVE_FLINK_STATUSES = {
    "STARTING",
    "UPDATING",
    "RUNNING",
    "AUTOSCALING",
    "ROLLED_BACK",
}


def _list_rcia_kinesis_streams(kinesis_client: Any, prefix: str = "rcia-") -> list[str]:
    streams: list[str] = []
    kwargs: dict[str, Any] = {}
    while True:
        resp = kinesis_client.list_streams(**kwargs)
        for name in resp.get("StreamNames", []):
            if name.startswith(prefix):
                streams.append(name)
        if not resp.get("HasMoreStreams"):
            break
        if resp.get("NextToken"):
            kwargs["NextToken"] = resp["NextToken"]
        elif resp.get("StreamNames"):
            kwargs["ExclusiveStartStreamName"] = resp["StreamNames"][-1]
        else:
            break
    return streams


def _paginate(
    fn: Any,
    result_key: str,
    *,
    token_param: str = "NextToken",
    next_key: str = "NextToken",
    **kwargs: Any,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    token: str | None = None
    while True:
        call_kw = dict(kwargs)
        if token:
            call_kw[token_param] = token
        resp = fn(**call_kw)
        items.extend(resp.get(result_key, []))
        token = resp.get(next_key)
        if not token:
            return items


def _audit_sagemaker(sm_client: Any, prefix: str = "rcia-") -> dict[str, list[str]]:
    endpoints = [
        ep.get("EndpointName", "")
        for ep in _paginate(sm_client.list_endpoints, "Endpoints", StatusEquals="InService")
        if ep.get("EndpointName", "").startswith(prefix)
    ]
    transform_jobs = [
        j.get("TransformJobName", "")
        for j in _paginate(sm_client.list_transform_jobs, "TransformJobSummaries", StatusEquals="InProgress")
        if j.get("TransformJobName", "").startswith(prefix)
    ]
    training_jobs = [
        j.get("TrainingJobName", "")
        for j in _paginate(sm_client.list_training_jobs, "TrainingJobSummaries", StatusEquals="InProgress")
        if j.get("TrainingJobName", "").startswith(prefix)
    ]
    models = [
        m.get("ModelName", "")
        for m in _paginate(sm_client.list_models, "Models", NameContains="rcia-")
        if m.get("ModelName")
    ]
    return {
        "in_service_endpoints": endpoints,
        "in_progress_transform_jobs": transform_jobs,
        "in_progress_training_jobs": training_jobs,
        "models": models,
    }


def _audit_flink(flink_client: Any) -> list[dict[str, Any]]:
    return [
        {"name": app.get("ApplicationName", ""), "status": str(app.get("ApplicationStatus", "")).upper()}
        for app in _paginate(flink_client.list_applications, "ApplicationSummaries")
        if str(app.get("ApplicationStatus", "")).upper() in _ACTIVE_FLINK_STATUSES
    ]


def _audit_ecr(ecr_client: Any, prefix: str = "rcia-") -> list[str]:
    return [
        repo.get("repositoryName", "")
        for repo in _paginate(
            ecr_client.describe_repositories,
            "repositories",
            token_param="nextToken",
            next_key="nextToken",
        )
        if repo.get("repositoryName", "").startswith(prefix)
    ]


def _audit_cw_logs(logs_client: Any) -> list[str]:
    groups: set[str] = set()
    for prefix in ("/aws/sagemaker/", "/rcia/"):
        for grp in _paginate(
            logs_client.describe_log_groups,
            "logGroups",
            token_param="nextToken",
            next_key="nextToken",
            logGroupNamePrefix=prefix,
        ):
            name = grp.get("logGroupName", "")
            if name:
                groups.add(name)
    return sorted(groups)


def audit_and_teardown(
    *,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    teardown: bool = False,
    dry_run: bool = False,
    session: boto3.Session | None = None,
) -> dict[str, Any]:
    """Audit active AWS resources and optionally tear them down."""
    aws_session = session or boto3.Session(region_name=region)

    try:
        kinesis_client = aws_session.client("kinesis", region_name=region)
        sm_client = aws_session.client("sagemaker", region_name=region)
        flink_client = aws_session.client("kinesisanalyticsv2", region_name=region)
        ecr_client = aws_session.client("ecr", region_name=region)
        logs_client = aws_session.client("logs", region_name=region)

        kinesis_streams = _list_rcia_kinesis_streams(kinesis_client)
        sagemaker_res = _audit_sagemaker(sm_client)
        flink_apps = _audit_flink(flink_client)
        ecr_repos = _audit_ecr(ecr_client)
        cw_log_groups = _audit_cw_logs(logs_client)
    except (NoCredentialsError, ClientError) as exc:
        if dry_run:
            return {
                "env": env,
                "region": region,
                "dry_run": True,
                "teardown": teardown,
                "credentials_available": False,
                "note": f"Offline dry-run (no live AWS audit executed: {exc})",
                "active_billable_count": 0,
                "resources": {
                    "kinesis_streams": [],
                    "sagemaker": {
                        "in_service_endpoints": [],
                        "in_progress_transform_jobs": [],
                        "in_progress_training_jobs": [],
                        "models": [],
                    },
                    "flink_applications": [],
                    "ecr_repositories": [],
                    "cloudwatch_log_groups": [],
                },
                "teardown_actions": [],
            }
        raise

    teardown_actions: list[str] = []
    if teardown:
        for stream_name in kinesis_streams:
            action = f"kinesis:delete_stream:{stream_name}"
            teardown_actions.append(action)
            if not dry_run:
                kinesis_client.delete_stream(
                    StreamName=stream_name, EnforceConsumerDeletion=True
                )

        for job_name in sagemaker_res["in_progress_transform_jobs"]:
            action = f"sagemaker:stop_transform_job:{job_name}"
            teardown_actions.append(action)
            if not dry_run:
                sm_client.stop_transform_job(TransformJobName=job_name)

        for job_name in sagemaker_res["in_progress_training_jobs"]:
            action = f"sagemaker:stop_training_job:{job_name}"
            teardown_actions.append(action)
            if not dry_run:
                sm_client.stop_training_job(TrainingJobName=job_name)

        for ep_name in sagemaker_res["in_service_endpoints"]:
            action = f"sagemaker:delete_endpoint:{ep_name}"
            teardown_actions.append(action)
            if not dry_run:
                sm_client.delete_endpoint(EndpointName=ep_name)

        for model_name in sagemaker_res["models"]:
            action = f"sagemaker:delete_model:{model_name}"
            teardown_actions.append(action)
            if not dry_run:
                sm_client.delete_model(ModelName=model_name)

        for app in flink_apps:
            app_name = app["name"]
            action = f"kinesisanalyticsv2:delete_application:{app_name}"
            teardown_actions.append(action)
            if not dry_run:
                desc = flink_client.describe_application(ApplicationName=app_name)
                ts = desc["ApplicationDetail"]["CreateTimestamp"]
                flink_client.delete_application(
                    ApplicationName=app_name, CreateTimestamp=ts
                )

        for group_name in cw_log_groups:
            action = f"logs:delete_log_group:{group_name}"
            teardown_actions.append(action)
            if not dry_run:
                logs_client.delete_log_group(logGroupName=group_name)

        if not dry_run:
            kinesis_streams = _list_rcia_kinesis_streams(kinesis_client)
            sagemaker_res = _audit_sagemaker(sm_client)
            flink_apps = _audit_flink(flink_client)
            cw_log_groups = _audit_cw_logs(logs_client)

    active_billable_count = (
        len(kinesis_streams)
        + len(sagemaker_res["in_service_endpoints"])
        + len(sagemaker_res["in_progress_transform_jobs"])
        + len(sagemaker_res["in_progress_training_jobs"])
        + len(flink_apps)
    )

    return {
        "env": env,
        "region": region,
        "dry_run": dry_run,
        "teardown": teardown,
        "credentials_available": True,
        "active_billable_count": active_billable_count,
        "resources": {
            "kinesis_streams": kinesis_streams,
            "sagemaker": sagemaker_res,
            "flink_applications": flink_apps,
            "ecr_repositories": ecr_repos,
            "cloudwatch_log_groups": cw_log_groups,
        },
        "teardown_actions": teardown_actions,
    }


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="check_running_resources",
        description="Audit and tear down active AWS resources for $0 idle spend.",
    )
    parser.add_argument("--env", default=DEFAULT_ENV, help="Environment prefix (default: dev).")
    parser.add_argument("--region", default=AWS_REGION, help="AWS region (default: us-east-1).")
    parser.add_argument(
        "--teardown",
        action="store_true",
        help="Delete active Kinesis/SageMaker/Flink/CloudWatch Log resources.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Audit only (do not execute mutating teardown calls).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    report = audit_and_teardown(
        env=args.env,
        region=args.region,
        teardown=args.teardown,
        dry_run=args.dry_run,
    )
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["active_billable_count"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
