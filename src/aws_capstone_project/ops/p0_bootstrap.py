"""P0 idempotent AWS infrastructure bootstrap (S3, DDB, Glue, Athena, Budget, IAM)."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from typing import Any

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

from aws_capstone_project.config import (
    ATHENA_SCAN_CUTOFF_BYTES,
    AWS_REGION,
    BUDGET_AMOUNT_USD,
    BUDGET_NOTIFICATION_THRESHOLDS,
    DEFAULT_ENV,
    S3_PREFIXES,
    SCRATCH_LIFECYCLE_DAYS,
    SCRATCH_LIFECYCLE_PREFIXES,
    athena_workgroup_name,
    bucket_name,
    budget_name,
    ddb_table_name,
    glue_db_name,
    sagemaker_role_name,
)


def build_bootstrap_plan(
    *,
    env: str,
    region: str,
    account_id: str,
    budget_email: str | None = None,
) -> dict[str, Any]:
    """Construct the declarative P0 infrastructure plan without mutating AWS."""
    bucket = bucket_name(env, account_id)
    table = ddb_table_name(env)
    glue_db = glue_db_name(env)
    wg = athena_workgroup_name(env)
    b_name = budget_name(env)
    role_name = sagemaker_role_name(env)

    bucket_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "DenyInsecureTransport",
                "Effect": "Deny",
                "Principal": "*",
                "Action": "s3:*",
                "Resource": [
                    f"arn:aws:s3:::{bucket}",
                    f"arn:aws:s3:::{bucket}/*",
                ],
                "Condition": {"Bool": {"aws:SecureTransport": "false"}},
            }
        ],
    }

    lifecycle_rules = [
        {
            "ID": f"expire-{prefix.rstrip('/').replace('/', '-')}-7d",
            "Filter": {"Prefix": prefix},
            "Status": "Enabled",
            "Expiration": {"Days": SCRATCH_LIFECYCLE_DAYS},
        }
        for prefix in SCRATCH_LIFECYCLE_PREFIXES
    ]

    athena_config = {
        "ResultConfiguration": {
            "OutputLocation": f"s3://{bucket}/athena-results/",
            "EncryptionConfiguration": {"EncryptionOption": "SSE_S3"},
        },
        "EnforceWorkGroupConfiguration": True,
        "PublishCloudWatchMetricsEnabled": True,
        "BytesScannedCutoffPerQuery": ATHENA_SCAN_CUTOFF_BYTES,
    }

    notifications = []
    for threshold in BUDGET_NOTIFICATION_THRESHOLDS:
        subscribers = (
            [{"SubscriptionType": "EMAIL", "Address": budget_email}]
            if budget_email
            else []
        )
        notifications.append(
            {
                "Notification": {
                    "NotificationType": "ACTUAL",
                    "ComparisonOperator": "GREATER_THAN",
                    "Threshold": float(threshold),
                    "ThresholdType": "PERCENTAGE",
                },
                "Subscribers": subscribers,
            }
        )

    budget_def = {
        "BudgetName": b_name,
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

    sagemaker_trust_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"Service": "sagemaker.amazonaws.com"},
                "Action": "sts:AssumeRole",
            }
        ],
    }

    sagemaker_inline_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "S3ListScopedPrefixes",
                "Effect": "Allow",
                "Action": ["s3:ListBucket"],
                "Resource": f"arn:aws:s3:::{bucket}",
                "Condition": {
                    "StringLike": {
                        "s3:prefix": ["models/*", "images/*", "raw/*"],
                    }
                },
            },
            {
                "Sid": "S3ObjectReadWrite",
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:PutObject"],
                "Resource": [
                    f"arn:aws:s3:::{bucket}/models/*",
                    f"arn:aws:s3:::{bucket}/images/*",
                    f"arn:aws:s3:::{bucket}/raw/*",
                ],
            },
            {
                "Sid": "EcrAuthToken",
                "Effect": "Allow",
                "Action": ["ecr:GetAuthorizationToken"],
                "Resource": "*",
            },
            {
                "Sid": "EcrPullDlcImages",
                "Effect": "Allow",
                "Action": [
                    "ecr:BatchCheckLayerAvailability",
                    "ecr:GetDownloadUrlForLayer",
                    "ecr:BatchGetImage",
                ],
                "Resource": f"arn:aws:ecr:{region}:763104351884:repository/*",
            },
            {
                "Sid": "CloudWatchSageMakerLogs",
                "Effect": "Allow",
                "Action": [
                    "logs:CreateLogGroup",
                    "logs:CreateLogStream",
                    "logs:PutLogEvents",
                ],
                "Resource": [
                    f"arn:aws:logs:{region}:{account_id}:log-group:/aws/sagemaker/*",
                    f"arn:aws:logs:{region}:{account_id}:log-group:/aws/sagemaker/*:*",
                ],
            },
        ],
    }

    return {
        "env": env,
        "region": region,
        "account_id": account_id,
        "s3": {
            "bucket": bucket,
            "prefixes": list(S3_PREFIXES),
            "public_access_block": {
                "BlockPublicAcls": True,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True,
            },
            "encryption": "AES256",
            "policy": bucket_policy,
            "lifecycle_rules": lifecycle_rules,
        },
        "dynamodb": {
            "table_name": table,
            "billing_mode": "PAY_PER_REQUEST",
            "attribute_definitions": [
                {"AttributeName": "PK", "AttributeType": "S"},
                {"AttributeName": "SK", "AttributeType": "S"},
            ],
            "key_schema": [
                {"AttributeName": "PK", "KeyType": "HASH"},
                {"AttributeName": "SK", "KeyType": "RANGE"},
            ],
        },
        "glue": {"database_name": glue_db},
        "athena": {"workgroup_name": wg, "configuration": athena_config},
        "budgets": {
            "budget": budget_def,
            "notifications_with_subscribers": notifications,
        },
        "iam": {
            "role_name": role_name,
            "policy_name": f"rcia-{env}-sagemaker-exec-policy",
            "trust_policy": sagemaker_trust_policy,
            "inline_policy": sagemaker_inline_policy,
        },
    }


def _ensure_s3(s3_client: Any, plan: dict[str, Any], region: str) -> dict[str, Any]:
    s3_spec = plan["s3"]
    bucket = s3_spec["bucket"]
    try:
        s3_client.head_bucket(Bucket=bucket)
        status = "existing"
    except ClientError:
        try:
            if region == "us-east-1":
                s3_client.create_bucket(Bucket=bucket)
            else:
                s3_client.create_bucket(
                    Bucket=bucket,
                    CreateBucketConfiguration={"LocationConstraint": region},
                )
            status = "created"
        except ClientError as exc:
            code = exc.response.get("Error", {}).get("Code", "")
            if code in {"BucketAlreadyOwnedByYou", "BucketAlreadyExists"}:
                s3_client.head_bucket(Bucket=bucket)
                status = "existing"
            else:
                raise

    s3_client.put_public_access_block(
        Bucket=bucket,
        PublicAccessBlockConfiguration=s3_spec["public_access_block"],
    )
    s3_client.put_bucket_encryption(
        Bucket=bucket,
        ServerSideEncryptionConfiguration={
            "Rules": [{"ApplyServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}]
        },
    )
    s3_client.put_bucket_lifecycle_configuration(
        Bucket=bucket,
        LifecycleConfiguration={"Rules": s3_spec["lifecycle_rules"]},
    )
    for prefix in s3_spec["prefixes"]:
        existing = s3_client.list_objects_v2(Bucket=bucket, Prefix=prefix, MaxKeys=1)
        if existing.get("KeyCount", 0) == 0:
            s3_client.put_object(Bucket=bucket, Key=prefix, Body=b"")
    s3_client.put_bucket_policy(Bucket=bucket, Policy=json.dumps(s3_spec["policy"]))

    return {"bucket": bucket, "status": status, "prefixes": len(s3_spec["prefixes"])}


def _ensure_dynamodb(ddb_client: Any, plan: dict[str, Any]) -> dict[str, Any]:
    spec = plan["dynamodb"]
    table = spec["table_name"]
    try:
        ddb_client.create_table(
            TableName=table,
            AttributeDefinitions=spec["attribute_definitions"],
            KeySchema=spec["key_schema"],
            BillingMode=spec["billing_mode"],
        )
        status = "created"
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") == "ResourceInUseException":
            status = "existing"
        else:
            raise

    waiter = ddb_client.get_waiter("table_exists")
    waiter.wait(TableName=table)
    return {"table_name": table, "status": status}


def _ensure_glue(glue_client: Any, plan: dict[str, Any]) -> dict[str, Any]:
    db_name = plan["glue"]["database_name"]
    try:
        glue_client.create_database(
            DatabaseInput={
                "Name": db_name,
                "Description": "DEPI AWS Capstone manufacturing defect & sensor lakehouse",
            }
        )
        status = "created"
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") == "AlreadyExistsException":
            status = "existing"
        else:
            raise
    return {"database_name": db_name, "status": status}


def _ensure_athena(athena_client: Any, plan: dict[str, Any]) -> dict[str, Any]:
    wg_name = plan["athena"]["workgroup_name"]
    cfg = plan["athena"]["configuration"]
    try:
        athena_client.create_work_group(
            Name=wg_name,
            Configuration=cfg,
            Description="Enforced 1 GB scan-cutoff workgroup for RCIA lakehouse",
        )
        status = "created"
    except ClientError as exc:
        msg = str(exc).lower()
        code = exc.response.get("Error", {}).get("Code", "")
        if code == "InvalidRequestException" and ("already created" in msg or "already exists" in msg):
            try:
                athena_client.update_work_group(
                    WorkGroup=wg_name,
                    ConfigurationUpdates={
                        "EnforceWorkGroupConfiguration": cfg["EnforceWorkGroupConfiguration"],
                        "ResultConfigurationUpdates": cfg["ResultConfiguration"],
                        "PublishCloudWatchMetricsEnabled": cfg["PublishCloudWatchMetricsEnabled"],
                        "BytesScannedCutoffPerQuery": cfg["BytesScannedCutoffPerQuery"],
                    },
                    State="ENABLED",
                )
                status = "updated"
            except NotImplementedError:
                athena_client.get_work_group(WorkGroup=wg_name)
                status = "existing"
        else:
            raise
    return {"workgroup_name": wg_name, "status": status}


def _ensure_budget(
    budgets_client: Any, plan: dict[str, Any], account_id: str
) -> dict[str, Any]:
    b_spec = plan["budgets"]
    budget_def = b_spec["budget"]
    notifications = [
        item for item in b_spec["notifications_with_subscribers"] if item["Subscribers"]
    ]
    kwargs: dict[str, Any] = {"AccountId": account_id, "Budget": budget_def}
    if notifications:
        kwargs["NotificationsWithSubscribers"] = notifications

    try:
        budgets_client.create_budget(**kwargs)
        status = "created"
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "")
        if code == "DuplicateRecordException":
            try:
                budgets_client.update_budget(AccountId=account_id, NewBudget=budget_def)
                status = "updated"
            except NotImplementedError:
                status = "existing"
        else:
            raise
    return {
        "budget_name": budget_def["BudgetName"],
        "status": status,
        "notifications_attached": len(notifications),
    }


def _ensure_iam_role(iam_client: Any, plan: dict[str, Any]) -> dict[str, Any]:
    iam_spec = plan["iam"]
    role_name = iam_spec["role_name"]
    trust_json = json.dumps(iam_spec["trust_policy"])
    try:
        resp = iam_client.create_role(
            RoleName=role_name,
            AssumeRolePolicyDocument=trust_json,
            Description="Least-privilege SageMaker Batch Transform execution role",
        )
        role_arn = resp["Role"]["Arn"]
        status = "created"
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") == "EntityAlreadyExists":
            iam_client.update_assume_role_policy(
                RoleName=role_name,
                PolicyDocument=trust_json,
            )
            role_arn = iam_client.get_role(RoleName=role_name)["Role"]["Arn"]
            status = "existing"
        else:
            raise

    iam_client.put_role_policy(
        RoleName=role_name,
        PolicyName=iam_spec["policy_name"],
        PolicyDocument=json.dumps(iam_spec["inline_policy"]),
    )
    return {"role_name": role_name, "role_arn": role_arn, "status": status}


def bootstrap_infrastructure(
    *,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    budget_email: str | None = None,
    dry_run: bool = False,
    session: boto3.Session | None = None,
    account_id: str | None = None,
) -> dict[str, Any]:
    """Provision P0 AWS resources idempotently, or return full JSON plan in dry-run."""
    aws_session = session or boto3.Session(region_name=region)

    resolved_account = account_id
    account_source = "explicit"
    if resolved_account is None:
        try:
            sts = aws_session.client("sts", region_name=region)
            resolved_account = sts.get_caller_identity()["Account"]
            account_source = "sts"
        except (NoCredentialsError, ClientError):
            if not dry_run:
                raise
            resolved_account = "000000000000"
            account_source = "dry_run_placeholder"

    plan = build_bootstrap_plan(
        env=env,
        region=region,
        account_id=resolved_account,
        budget_email=budget_email,
    )

    if dry_run:
        return {
            "dry_run": True,
            "account_source": account_source,
            "plan": plan,
        }

    s3_res = _ensure_s3(aws_session.client("s3", region_name=region), plan, region)
    ddb_res = _ensure_dynamodb(aws_session.client("dynamodb", region_name=region), plan)
    glue_res = _ensure_glue(aws_session.client("glue", region_name=region), plan)
    athena_res = _ensure_athena(aws_session.client("athena", region_name=region), plan)
    budget_res = _ensure_budget(
        aws_session.client("budgets", region_name=region), plan, resolved_account
    )
    iam_res = _ensure_iam_role(aws_session.client("iam", region_name=region), plan)

    return {
        "dry_run": False,
        "env": env,
        "region": region,
        "account_id": resolved_account,
        "resources": {
            "s3": s3_res,
            "dynamodb": ddb_res,
            "glue": glue_res,
            "athena": athena_res,
            "budgets": budget_res,
            "iam": iam_res,
        },
    }


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="p0_bootstrap",
        description="Idempotent P0 AWS infrastructure bootstrap for DEPI AWS Capstone.",
    )
    parser.add_argument("--env", default=DEFAULT_ENV, help="Environment prefix (default: dev).")
    parser.add_argument("--region", default=AWS_REGION, help="AWS region (default: us-east-1).")
    parser.add_argument(
        "--budget-email",
        default=None,
        help="Email address for $40 AWS Budget alert notifications.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print JSON plan without calling mutating AWS APIs.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    result = bootstrap_infrastructure(
        env=args.env,
        region=args.region,
        budget_email=args.budget_email,
        dry_run=args.dry_run,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
