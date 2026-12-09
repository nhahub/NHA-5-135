"""Offline unit & moto/Stubber tests for P0 AWS ops (bootstrap, bedrock check, teardown)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from unittest.mock import patch

import boto3
from botocore.stub import Stubber
from moto import mock_aws

from aws_capstone_project.config import (
    ATHENA_SCAN_CUTOFF_BYTES,
    BUDGET_AMOUNT_USD,
    BUDGET_NOTIFICATION_THRESHOLDS,
    DEFAULT_BEDROCK_MODEL,
    S3_PREFIXES,
    SONNET_BEDROCK_MODEL,
    athena_workgroup_name,
    bucket_name,
    ddb_table_name,
    glue_db_name,
    sagemaker_role_name,
)
from aws_capstone_project.ops.check_running_resources import audit_and_teardown
from aws_capstone_project.ops.p0_bootstrap import bootstrap_infrastructure
from aws_capstone_project.ops.p0_check_bedrock import (
    check_bedrock_models,
    resolve_inference_profile_id,
)


class _MixedSession:
    """Delegate AWS clients to moto while injecting Stubber-backed clients for unsupported services."""

    def __init__(self, base_session: boto3.Session, overrides: dict[str, object]) -> None:
        self._base = base_session
        self._overrides = overrides

    def client(self, service_name: str, region_name: str | None = None, **kwargs: object) -> object:
        if service_name in self._overrides:
            return self._overrides[service_name]
        return self._base.client(service_name, region_name=region_name, **kwargs)


def test_p0_bootstrap_dry_run_produces_full_plan() -> None:
    res = bootstrap_infrastructure(
        env="dev",
        region="us-east-1",
        budget_email="ops@example.com",
        dry_run=True,
        account_id="123456789012",
    )
    assert res["dry_run"] is True
    plan = res["plan"]

    assert plan["s3"]["bucket"] == "rcia-dev-123456789012-data"
    assert tuple(plan["s3"]["prefixes"]) == S3_PREFIXES
    assert len(plan["s3"]["prefixes"]) == 7
    assert plan["s3"]["encryption"] == "AES256"
    assert all(plan["s3"]["public_access_block"].values())
    assert plan["s3"]["policy"]["Statement"][0]["Condition"] == {
        "Bool": {"aws:SecureTransport": "false"}
    }
    assert len(plan["s3"]["lifecycle_rules"]) == 2
    assert all(r["Expiration"]["Days"] == 7 for r in plan["s3"]["lifecycle_rules"])

    assert plan["dynamodb"]["table_name"] == "rcia-dev-state"
    assert plan["dynamodb"]["billing_mode"] == "PAY_PER_REQUEST"
    assert plan["dynamodb"]["key_schema"] == [
        {"AttributeName": "PK", "KeyType": "HASH"},
        {"AttributeName": "SK", "KeyType": "RANGE"},
    ]

    assert plan["glue"]["database_name"] == "rcia_dev_db"
    athena_cfg = plan["athena"]["configuration"]
    assert athena_cfg["EnforceWorkGroupConfiguration"] is True
    assert athena_cfg["BytesScannedCutoffPerQuery"] == ATHENA_SCAN_CUTOFF_BYTES

    budget_spec = plan["budgets"]
    assert budget_spec["budget"]["BudgetLimit"] == {"Amount": "40", "Unit": "USD"}
    thresholds = [
        item["Notification"]["Threshold"]
        for item in budget_spec["notifications_with_subscribers"]
    ]
    assert thresholds == list(BUDGET_NOTIFICATION_THRESHOLDS)
    assert all(
        item["Subscribers"] == [{"SubscriptionType": "EMAIL", "Address": "ops@example.com"}]
        for item in budget_spec["notifications_with_subscribers"]
    )

    inline_actions = {
        act
        for stmt in plan["iam"]["inline_policy"]["Statement"]
        for act in stmt["Action"]
    }
    assert "ecr:GetAuthorizationToken" in inline_actions
    assert "ecr:BatchGetImage" in inline_actions
    assert "ecr:GetDownloadUrlForLayer" in inline_actions
    assert "ecr:BatchCheckLayerAvailability" in inline_actions


@mock_aws
def test_p0_bootstrap_moto_and_budget_stubber_idempotent(dummy_session: boto3.Session) -> None:
    account_id = dummy_session.client("sts", region_name="us-east-1").get_caller_identity()["Account"]
    budgets_client = dummy_session.client("budgets", region_name="us-east-1")
    budgets_stubber = Stubber(budgets_client)

    expected_budget = {
        "BudgetName": "rcia-dev-monthly-cap",
        "BudgetLimit": {"Amount": str(int(BUDGET_AMOUNT_USD)), "Unit": "USD"},
        "CostTypes": {
            "IncludeTax": True,
            "IncludeSubscription": True,
            "UseBlended": False,
            "IncludeRefund": False,
            "IncludeCredit": False,
            "IncludeUpfront": True,
            "IncludeRecurring": True,
            "IncludeOtherSubscription": True,
            "IncludeSupport": True,
            "IncludeDiscount": True,
            "UseAmortized": False,
        },
        "TimeUnit": "MONTHLY",
        "BudgetType": "COST",
    }
    expected_notifications = [
        {
            "Notification": {
                "NotificationType": "ACTUAL",
                "ComparisonOperator": "GREATER_THAN",
                "Threshold": float(t),
                "ThresholdType": "PERCENTAGE",
            },
            "Subscribers": [{"SubscriptionType": "EMAIL", "Address": "ops@example.com"}],
        }
        for t in BUDGET_NOTIFICATION_THRESHOLDS
    ]

    # First run: create_budget succeeds; second run: DuplicateRecordException -> update_budget
    budgets_stubber.add_response(
        "create_budget",
        {},
        expected_params={
            "AccountId": account_id,
            "Budget": expected_budget,
            "NotificationsWithSubscribers": expected_notifications,
        },
    )
    budgets_stubber.add_client_error(
        "create_budget",
        service_error_code="DuplicateRecordException",
        service_message="Budget already exists",
    )
    budgets_stubber.add_response(
        "update_budget",
        {},
        expected_params={"AccountId": account_id, "NewBudget": expected_budget},
    )

    mixed_session = _MixedSession(dummy_session, {"budgets": budgets_client})
    with budgets_stubber:
        res1 = bootstrap_infrastructure(
            env="dev",
            region="us-east-1",
            budget_email="ops@example.com",
            dry_run=False,
            session=mixed_session,  # type: ignore[arg-type]
        )
        res2 = bootstrap_infrastructure(
            env="dev",
            region="us-east-1",
            budget_email="ops@example.com",
            dry_run=False,
            session=mixed_session,  # type: ignore[arg-type]
        )

    assert res1["resources"]["s3"]["status"] == "created"
    assert res1["resources"]["dynamodb"]["status"] == "created"
    assert res1["resources"]["glue"]["status"] == "created"
    assert res1["resources"]["athena"]["status"] == "created"
    assert res1["resources"]["budgets"]["status"] == "created"
    assert res1["resources"]["budgets"]["notifications_attached"] == 4
    assert res1["resources"]["iam"]["status"] == "created"

    # Second run must be idempotent
    assert res2["resources"]["s3"]["status"] == "existing"
    assert res2["resources"]["dynamodb"]["status"] == "existing"
    assert res2["resources"]["glue"]["status"] == "existing"
    assert res2["resources"]["athena"]["status"] in {"existing", "updated"}
    assert res2["resources"]["budgets"]["status"] == "updated"
    assert res2["resources"]["iam"]["status"] == "existing"

    # Verify real moto state
    s3 = dummy_session.client("s3", region_name="us-east-1")
    bkt = bucket_name("dev", account_id)
    bpa = s3.get_public_access_block(Bucket=bkt)["PublicAccessBlockConfiguration"]
    assert all(bpa.values())
    enc = s3.get_bucket_encryption(Bucket=bkt)["ServerSideEncryptionConfiguration"]["Rules"]
    assert enc[0]["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256"
    pol = json.loads(s3.get_bucket_policy(Bucket=bkt)["Policy"])
    assert pol["Statement"][0]["Condition"] == {"Bool": {"aws:SecureTransport": "false"}}
    lc_rules = s3.get_bucket_lifecycle_configuration(Bucket=bkt)["Rules"]
    assert len(lc_rules) == 2
    assert all(r["Expiration"]["Days"] == 7 for r in lc_rules)
    objs = {o["Key"] for o in s3.list_objects_v2(Bucket=bkt).get("Contents", [])}
    assert set(S3_PREFIXES).issubset(objs)

    ddb = dummy_session.client("dynamodb", region_name="us-east-1")
    desc = ddb.describe_table(TableName=ddb_table_name("dev"))["Table"]
    assert desc["KeySchema"] == [
        {"AttributeName": "PK", "KeyType": "HASH"},
        {"AttributeName": "SK", "KeyType": "RANGE"},
    ]

    glue = dummy_session.client("glue", region_name="us-east-1")
    assert glue.get_database(Name=glue_db_name("dev"))["Database"]["Name"] == "rcia_dev_db"

    athena = dummy_session.client("athena", region_name="us-east-1")
    wg_cfg = athena.get_work_group(WorkGroup=athena_workgroup_name("dev"))["WorkGroup"]["Configuration"]
    assert wg_cfg["EnforceWorkGroupConfiguration"] is True
    assert wg_cfg["BytesScannedCutoffPerQuery"] == ATHENA_SCAN_CUTOFF_BYTES

    iam = dummy_session.client("iam", region_name="us-east-1")
    role_pol = iam.get_role_policy(
        RoleName=sagemaker_role_name("dev"),
        PolicyName="rcia-dev-sagemaker-exec-policy",
    )["PolicyDocument"]
    ecr_actions = {
        act
        for stmt in role_pol["Statement"]
        for act in stmt["Action"]
        if act.startswith("ecr:")
    }
    assert {"ecr:GetAuthorizationToken", "ecr:BatchGetImage", "ecr:GetDownloadUrlForLayer"}.issubset(
        ecr_actions
    )


def test_p0_check_bedrock_profile_resolution_and_converse_stubber(
    dummy_session: boto3.Session,
) -> None:
    bedrock_ctrl = dummy_session.client("bedrock", region_name="us-east-1")
    bedrock_rt = dummy_session.client("bedrock-runtime", region_name="us-east-1")

    ctrl_stub = Stubber(bedrock_ctrl)
    rt_stub = Stubber(bedrock_rt)

    haiku_resolved = DEFAULT_BEDROCK_MODEL
    sonnet_resolved = SONNET_BEDROCK_MODEL

    def _profile_summary(pid: str) -> dict[str, object]:
        now = datetime(2026, 12, 8, tzinfo=timezone.utc)
        return {
            "inferenceProfileName": pid,
            "createdAt": now,
            "updatedAt": now,
            "inferenceProfileArn": f"arn:aws:bedrock:us-east-1:123456789012:inference-profile/{pid}",
            "models": [{"modelArn": f"arn:aws:bedrock:us-east-1::foundation-model/{pid}"}],
            "inferenceProfileId": pid,
            "status": "ACTIVE",
            "type": "SYSTEM_DEFINED",
        }

    # resolve_inference_profile_id standalone + check_bedrock_models (2 calls)
    for _ in range(3):
        ctrl_stub.add_response(
            "list_inference_profiles",
            {
                "inferenceProfileSummaries": [
                    _profile_summary(haiku_resolved),
                    _profile_summary(sonnet_resolved),
                ]
            },
        )

    for resolved_id in (haiku_resolved, sonnet_resolved):
        rt_stub.add_response(
            "converse",
            {
                "output": {"message": {"role": "assistant", "content": [{"text": "OK"}]}},
                "stopReason": "end_turn",
                "usage": {"inputTokens": 4, "outputTokens": 2, "totalTokens": 6},
                "metrics": {"latencyMs": 12},
            },
            expected_params={
                "modelId": resolved_id,
                "messages": [{"role": "user", "content": [{"text": "Reply with OK."}]}],
                "inferenceConfig": {"maxTokens": 16, "temperature": 0.0},
            },
        )

    with ctrl_stub, rt_stub:
        assert resolve_inference_profile_id(bedrock_ctrl, DEFAULT_BEDROCK_MODEL) == haiku_resolved
        report = check_bedrock_models(
            models=[DEFAULT_BEDROCK_MODEL, SONNET_BEDROCK_MODEL],
            region="us-east-1",
            bedrock_client=bedrock_ctrl,
            runtime_client=bedrock_rt,
        )

    assert report["all_passed"] is True
    assert len(report["results"]) == 2
    assert report["results"][0]["resolved_model"] == haiku_resolved
    assert report["results"][1]["resolved_model"] == sonnet_resolved
    assert all(r["passed"] and r["response_text"] == "OK" for r in report["results"])


@mock_aws
def test_check_running_resources_audit_and_teardown(dummy_session: boto3.Session) -> None:
    kinesis = dummy_session.client("kinesis", region_name="us-east-1")
    kinesis.create_stream(StreamName="rcia-dev-events", ShardCount=1)

    logs = dummy_session.client("logs", region_name="us-east-1")
    logs.create_log_group(logGroupName="/aws/sagemaker/TransformJobs")

    sm_client = dummy_session.client("sagemaker", region_name="us-east-1")
    sm_stub = Stubber(sm_client)
    flink_client = dummy_session.client("kinesisanalyticsv2", region_name="us-east-1")
    flink_stub = Stubber(flink_client)

    now = datetime(2026, 12, 8, 12, 0, 0, tzinfo=timezone.utc)

    # First audit pass: 1 endpoint, 1 transform job, 1 model, 1 active Flink app
    sm_stub.add_response(
        "list_endpoints",
        {
            "Endpoints": [
                {
                    "EndpointName": "rcia-dev-ep",
                    "EndpointArn": "arn:aws:sagemaker:us-east-1:123456789012:endpoint/rcia-dev-ep",
                    "CreationTime": now,
                    "LastModifiedTime": now,
                    "EndpointStatus": "InService",
                }
            ]
        },
        expected_params={"StatusEquals": "InService"},
    )
    sm_stub.add_response(
        "list_transform_jobs",
        {
            "TransformJobSummaries": [
                {
                    "TransformJobName": "rcia-dev-bt-1",
                    "TransformJobArn": "arn:aws:sagemaker:us-east-1:123456789012:transform-job/rcia-dev-bt-1",
                    "CreationTime": now,
                    "TransformJobStatus": "InProgress",
                }
            ]
        },
        expected_params={"StatusEquals": "InProgress"},
    )
    sm_stub.add_response(
        "list_training_jobs",
        {"TrainingJobSummaries": []},
        expected_params={"StatusEquals": "InProgress"},
    )
    sm_stub.add_response(
        "list_models",
        {
            "Models": [
                {
                    "ModelName": "rcia-dev-resnet18",
                    "ModelArn": "arn:aws:sagemaker:us-east-1:123456789012:model/rcia-dev-resnet18",
                    "CreationTime": now,
                }
            ]
        },
        expected_params={"NameContains": "rcia-"},
    )
    flink_stub.add_response(
        "list_applications",
        {
            "ApplicationSummaries": [
                {
                    "ApplicationName": "rcia-dev-flink",
                    "ApplicationARN": "arn:aws:kinesisanalytics:us-east-1:123456789012:application/rcia-dev-flink",
                    "ApplicationStatus": "RUNNING",
                    "ApplicationVersionId": 1,
                    "RuntimeEnvironment": "FLINK-1_18",
                }
            ]
        },
    )

    # Teardown mutations
    sm_stub.add_response("stop_transform_job", {}, expected_params={"TransformJobName": "rcia-dev-bt-1"})
    sm_stub.add_response("delete_endpoint", {}, expected_params={"EndpointName": "rcia-dev-ep"})
    sm_stub.add_response("delete_model", {}, expected_params={"ModelName": "rcia-dev-resnet18"})
    flink_stub.add_response(
        "describe_application",
        {
            "ApplicationDetail": {
                "ApplicationARN": "arn:aws:kinesisanalytics:us-east-1:123456789012:application/rcia-dev-flink",
                "ApplicationName": "rcia-dev-flink",
                "RuntimeEnvironment": "FLINK-1_18",
                "ApplicationStatus": "RUNNING",
                "ApplicationVersionId": 1,
                "CreateTimestamp": now,
            }
        },
        expected_params={"ApplicationName": "rcia-dev-flink"},
    )
    flink_stub.add_response(
        "delete_application",
        {},
        expected_params={"ApplicationName": "rcia-dev-flink", "CreateTimestamp": now},
    )

    # Post-teardown re-audit returns clean empty lists
    sm_stub.add_response("list_endpoints", {"Endpoints": []}, expected_params={"StatusEquals": "InService"})
    sm_stub.add_response("list_transform_jobs", {"TransformJobSummaries": []}, expected_params={"StatusEquals": "InProgress"})
    sm_stub.add_response("list_training_jobs", {"TrainingJobSummaries": []}, expected_params={"StatusEquals": "InProgress"})
    sm_stub.add_response("list_models", {"Models": []}, expected_params={"NameContains": "rcia-"})
    flink_stub.add_response("list_applications", {"ApplicationSummaries": []})

    mixed_session = _MixedSession(
        dummy_session,
        {"sagemaker": sm_client, "kinesisanalyticsv2": flink_client},
    )
    with sm_stub, flink_stub:
        report = audit_and_teardown(
            env="dev",
            region="us-east-1",
            teardown=True,
            dry_run=False,
            session=mixed_session,  # type: ignore[arg-type]
        )

    assert report["active_billable_count"] == 0
    assert "kinesis:delete_stream:rcia-dev-events" in report["teardown_actions"]
    assert "sagemaker:stop_transform_job:rcia-dev-bt-1" in report["teardown_actions"]
    assert "sagemaker:delete_endpoint:rcia-dev-ep" in report["teardown_actions"]
    assert "sagemaker:delete_model:rcia-dev-resnet18" in report["teardown_actions"]
    assert "kinesisanalyticsv2:delete_application:rcia-dev-flink" in report["teardown_actions"]
    assert "logs:delete_log_group:/aws/sagemaker/TransformJobs" in report["teardown_actions"]
    assert kinesis.list_streams()["StreamNames"] == []


def test_check_running_resources_dry_run_without_credentials(dummy_session: boto3.Session) -> None:
    with patch.object(dummy_session, "client", side_effect=Exception("should not fail on NoCredentials")):
        pass
    # Simulate NoCredentialsError via botocore
    from botocore.exceptions import NoCredentialsError

    class _NoCredSession:
        def client(self, *args: object, **kwargs: object) -> object:
            raise NoCredentialsError()

    report = audit_and_teardown(
        env="dev",
        region="us-east-1",
        dry_run=True,
        session=_NoCredSession(),  # type: ignore[arg-type]
    )
    assert report["dry_run"] is True
    assert report["credentials_available"] is False
    assert report["active_billable_count"] == 0


def test_deploy_ecs_dry_run_plan() -> None:
    from aws_capstone_project.ops.deploy_ecs import deploy_viewer_to_ecs

    res = deploy_viewer_to_ecs(env="dev", region="us-east-1", dry_run=True)
    assert res["dry_run"] is True
    plan = res["plan"]
    assert plan["stack_name"] == "rcia-dev-ecs"
    assert plan["ecr_repository"] == "rcia-dev-viewer"
    assert plan["parameters"]["IngressCidr"] == "0.0.0.0/0"
