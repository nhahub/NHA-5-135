"""Provision baseline AWS resources (S3, DynamoDB, IAM, $40 Budget) for Phase P0."""

from __future__ import annotations

import argparse
import json
from typing import Any

import boto3
from botocore.exceptions import ClientError

from aws_capstone_project.config import (
    AWS_REGION,
    BUDGET_LIMIT_USD,
    BUDGET_THRESHOLDS,
    DDB_TABLE_PREFIX,
    S3_PREFIXES,
    SCRATCH_EXPIRATION_DAYS,
    SCRATCH_LIFECYCLE_PREFIXES,
)


def build_bucket_name(env: str, account_id: str) -> str:
    """Return deterministic private S3 bucket name."""
    return f"rcia-{env}-{account_id}-data"


def build_https_only_policy(bucket_name: str) -> dict[str, Any]:
    """Return S3 bucket policy denying all non-TLS (aws:SecureTransport=false) access."""
    return {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "DenyInsecureTransport",
                "Effect": "Deny",
                "Principal": "*",
                "Action": "s3:*",
                "Resource": [
                    f"arn:aws:s3:::{bucket_name}",
                    f"arn:aws:s3:::{bucket_name}/*",
                ],
                "Condition": {"Bool": {"aws:SecureTransport": "false"}},
            }
        ],
    }


def build_scoped_iam_policy(bucket_name: str, table_arn: str, region: str = AWS_REGION) -> dict[str, Any]:
    """Return least-privilege IAM policy with S3 prefix list and Bedrock profile scopes."""
    return {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "S3PrefixList",
                "Effect": "Allow",
                "Action": ["s3:ListBucket"],
                "Resource": [f"arn:aws:s3:::{bucket_name}"],
                "Condition": {
                    "StringLike": {
                        "s3:prefix": [f"{prefix}*" for prefix in S3_PREFIXES]
                    }
                },
            },
            {
                "Sid": "S3ObjectRW",
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:PutObject"],
                "Resource": [f"arn:aws:s3:::{bucket_name}/{prefix}*" for prefix in S3_PREFIXES],
            },
            {
                "Sid": "DynamoDBState",
                "Effect": "Allow",
                "Action": [
                    "dynamodb:PutItem",
                    "dynamodb:GetItem",
                    "dynamodb:Query",
                ],
                "Resource": [table_arn],
            },
            {
                "Sid": "BedrockInvoke",
                "Effect": "Allow",
                "Action": ["bedrock:InvokeModel"],
                "Resource": [
                    f"arn:aws:bedrock:{region}:*:inference-profile/*",
                    "arn:aws:bedrock:*::foundation-model/*",
                ],
            },
        ],
    }


def ensure_s3_bucket(s3_client: Any, bucket_name: str, region: str = AWS_REGION) -> None:
    """Create and harden the project S3 bucket with SSE-S3, BPA, TLS, and lifecycle."""
    try:
        s3_client.head_bucket(Bucket=bucket_name)
    except ClientError:
        kwargs: dict[str, Any] = {"Bucket": bucket_name}
        if region != "us-east-1":
            kwargs["CreateBucketConfiguration"] = {"LocationConstraint": region}
        s3_client.create_bucket(**kwargs)

    s3_client.put_public_access_block(
        Bucket=bucket_name,
        PublicAccessBlockConfiguration={
            "BlockPublicAcls": True,
            "IgnorePublicAcls": True,
            "BlockPublicPolicy": True,
            "RestrictPublicBuckets": True,
        },
    )
    s3_client.put_bucket_encryption(
        Bucket=bucket_name,
        ServerSideEncryptionConfiguration={
            "Rules": [{"ApplyServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}]
        },
    )
    s3_client.put_bucket_policy(
        Bucket=bucket_name,
        Policy=json.dumps(build_https_only_policy(bucket_name)),
    )
    s3_client.put_bucket_lifecycle_configuration(
        Bucket=bucket_name,
        LifecycleConfiguration={
            "Rules": [
                {
                    "ID": f"expire-{p.rstrip('/')}",
                    "Status": "Enabled",
                    "Filter": {"Prefix": p},
                    "Expiration": {"Days": SCRATCH_EXPIRATION_DAYS},
                }
                for p in SCRATCH_LIFECYCLE_PREFIXES
            ]
        },
    )
    for prefix in S3_PREFIXES:
        s3_client.put_object(Bucket=bucket_name, Key=prefix, Body=b"")


def ensure_dynamodb_table(ddb_client: Any, table_name: str) -> str:
    """Create On-Demand DynamoDB table with composite (PK, SK) key if missing."""
    try:
        resp = ddb_client.describe_table(TableName=table_name)
        return str(resp["Table"]["TableArn"])
    except ClientError as exc:
        if exc.response["Error"]["Code"] != "ResourceNotFoundException":
            raise
    resp = ddb_client.create_table(
        TableName=table_name,
        BillingMode="PAY_PER_REQUEST",
        AttributeDefinitions=[
            {"AttributeName": "PK", "AttributeType": "S"},
            {"AttributeName": "SK", "AttributeType": "S"},
        ],
        KeySchema=[
            {"AttributeName": "PK", "KeyType": "HASH"},
            {"AttributeName": "SK", "KeyType": "RANGE"},
        ],
    )
    waiter = ddb_client.get_waiter("table_exists")
    waiter.wait(TableName=table_name)
    return str(resp["TableDescription"]["TableArn"])


def ensure_budget_alarm(budgets_client: Any, account_id: str, email: str | None) -> None:
    """Create $40 AWS Budget with 50/75/90/100% forecast/actual notifications."""
    budget_name = "rcia-capstone-40usd-cap"
    budget_def = {
        "BudgetName": budget_name,
        "BudgetLimit": {"Amount": f"{BUDGET_LIMIT_USD:.2f}", "Unit": "USD"},
        "CostTypes": {"IncludeCredit": False, "IncludeRefund": False},
        "TimeUnit": "MONTHLY",
        "BudgetType": "COST",
    }
    notifications = []
    if email:
        notifications = [
            {
                "Notification": {
                    "NotificationType": "ACTUAL",
                    "ComparisonOperator": "GREATER_THAN",
                    "Threshold": pct,
                    "ThresholdType": "PERCENTAGE",
                },
                "Subscribers": [{"SubscriptionType": "EMAIL", "Address": email}],
            }
            for pct in BUDGET_THRESHOLDS
        ]
    try:
        budgets_client.describe_budget(AccountId=account_id, BudgetName=budget_name)
    except ClientError:
        kwargs: dict[str, Any] = {"AccountId": account_id, "Budget": budget_def}
        if notifications:
            kwargs["NotificationsWithSubscribers"] = notifications
        budgets_client.create_budget(**kwargs)


def bootstrap(env: str = "dev", region: str = AWS_REGION, email: str | None = None, dry_run: bool = False) -> dict[str, Any]:
    """Run P0 AWS resource bootstrap or return rendered specs in dry-run mode."""
    if dry_run:
        bucket = build_bucket_name(env, "000000000000")
        table_name = f"{DDB_TABLE_PREFIX}-{env}"
        table_arn = f"arn:aws:dynamodb:{region}:000000000000:table/{table_name}"
        return {
            "dry_run": True,
            "bucket": bucket,
            "table_name": table_name,
            "iam_policy": build_scoped_iam_policy(bucket, table_arn, region),
            "budget_limit_usd": BUDGET_LIMIT_USD,
        }

    sts = boto3.client("sts", region_name=region)
    account_id = sts.get_caller_identity()["Account"]
    bucket = build_bucket_name(env, account_id)
    table_name = f"{DDB_TABLE_PREFIX}-{env}"

    s3 = boto3.client("s3", region_name=region)
    ddb = boto3.client("dynamodb", region_name=region)
    budgets = boto3.client("budgets", region_name=region)

    ensure_s3_bucket(s3, bucket, region)
    table_arn = ensure_dynamodb_table(ddb, table_name)
    ensure_budget_alarm(budgets, account_id, email)
    return {
        "dry_run": False,
        "account_id": account_id,
        "bucket": bucket,
        "table_name": table_name,
        "table_arn": table_arn,
        "iam_policy": build_scoped_iam_policy(bucket, table_arn, region),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bootstrap P0 AWS resources.")
    parser.add_argument("--env", default="dev")
    parser.add_argument("--region", default=AWS_REGION)
    parser.add_argument("--email", default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    result = bootstrap(env=args.env, region=args.region, email=args.email, dry_run=args.dry_run)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
