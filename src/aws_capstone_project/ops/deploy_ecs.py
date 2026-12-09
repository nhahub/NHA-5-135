"""Build, push to ECR, and deploy/teardown the ECS Fargate + ALB viewer stack."""

from __future__ import annotations

import argparse
import base64
import json
import subprocess
import sys
import time
import urllib.request
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import boto3
from botocore.exceptions import ClientError

from aws_capstone_project.config import AWS_REGION, DEFAULT_ENV, bucket_name
from aws_capstone_project.ops.check_running_resources import audit_and_teardown
from aws_capstone_project.ops.p0_bootstrap import bootstrap_infrastructure
from aws_capstone_project.sim.manual_doc import MANUAL_S3_KEY, upload_manual_to_s3

REPO_ROOT = Path(__file__).resolve().parents[3]
TEMPLATE_PATH = REPO_ROOT / "infra" / "ecs-fargate.yaml"


def ecr_repo_name(env: str) -> str:
    return f"rcia-{env}-viewer"


def cfn_stack_name(env: str) -> str:
    return f"rcia-{env}-ecs"


def build_ecs_deploy_plan(
    *,
    env: str,
    region: str,
    account_id: str,
    vpc_id: str,
    subnet_ids: Sequence[str],
    ingress_cidr: str = "0.0.0.0/0",
    desired_count: int = 1,
) -> dict[str, Any]:
    """Build declarative ECS Fargate + ALB deployment parameters without mutating AWS."""
    repo = ecr_repo_name(env)
    stack = cfn_stack_name(env)
    bkt = bucket_name(env, account_id)
    image_uri = f"{account_id}.dkr.ecr.{region}.amazonaws.com/{repo}:latest"
    return {
        "env": env,
        "region": region,
        "account_id": account_id,
        "stack_name": stack,
        "ecr_repository": repo,
        "image_uri": image_uri,
        "template_path": str(TEMPLATE_PATH),
        "parameters": {
            "EnvName": env,
            "VpcId": vpc_id,
            "SubnetIds": ",".join(subnet_ids),
            "ImageUri": image_uri,
            "S3BucketName": bkt,
            "DesiredCount": str(desired_count),
            "IngressCidr": ingress_cidr,
        },
    }


def _discover_default_vpc_and_subnets(ec2_client: Any) -> tuple[str, list[str]]:
    vpcs = ec2_client.describe_vpcs(
        Filters=[{"Name": "isDefault", "Values": ["true"]}]
    ).get("Vpcs", [])
    if not vpcs:
        raise RuntimeError("No default VPC found in region; provide --vpc-id and --subnet-ids.")
    vpc_id = str(vpcs[0]["VpcId"])
    subnets = ec2_client.describe_subnets(
        Filters=[{"Name": "vpc-id", "Values": [vpc_id]}]
    ).get("Subnets", [])
    public_subnets = [
        str(s["SubnetId"]) for s in subnets if s.get("MapPublicIpOnLaunch", False)
    ]
    if len(public_subnets) < 2:
        public_subnets = [str(s["SubnetId"]) for s in subnets]
    if len(public_subnets) < 2:
        raise RuntimeError(f"Need >= 2 subnets in VPC {vpc_id}, found {len(public_subnets)}")
    return vpc_id, public_subnets


def _ensure_ecr_and_push_image(
    *,
    ecr_client: Any,
    account_id: str,
    region: str,
    repo_name: str,
    image_uri: str,
) -> None:
    try:
        ecr_client.describe_repositories(repositoryNames=[repo_name])
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") != "RepositoryNotFoundException":
            raise
        ecr_client.create_repository(
            repositoryName=repo_name,
            imageScanningConfiguration={"scanOnPush": False},
        )

    auth = ecr_client.get_authorization_token()["authorizationData"][0]
    token = base64.b64decode(auth["authorizationToken"]).decode("utf-8")
    user, password = token.split(":", 1)
    registry = f"{account_id}.dkr.ecr.{region}.amazonaws.com"

    subprocess.run(
        ["docker", "login", "--username", user, "--password-stdin", registry],
        input=password,
        text=True,
        check=True,
    )
    subprocess.run(
        ["docker", "build", "--platform", "linux/amd64", "-t", image_uri, str(REPO_ROOT)],
        check=True,
    )
    subprocess.run(["docker", "push", image_uri], check=True)


def deploy_viewer_to_ecs(
    *,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    ingress_cidr: str = "0.0.0.0/0",
    desired_count: int = 1,
    dry_run: bool = False,
    session: boto3.Session | None = None,
) -> dict[str, Any]:
    """Ensure P0 infra, build & push Docker image to ECR, and deploy ECS Fargate + ALB."""
    if dry_run:
        plan = build_ecs_deploy_plan(
            env=env,
            region=region,
            account_id="000000000000",
            vpc_id="vpc-00000000",
            subnet_ids=["subnet-11111111", "subnet-22222222"],
            ingress_cidr=ingress_cidr,
            desired_count=desired_count,
        )
        return {"dry_run": True, "plan": plan}

    sess = session or boto3.Session(region_name=region)
    account_id = sess.client("sts", region_name=region).get_caller_identity()["Account"]
    bootstrap_infrastructure(env=env, region=region, dry_run=False, session=sess, account_id=account_id)
    upload_manual_to_s3(
        bucket=bucket_name(env, account_id),
        key=MANUAL_S3_KEY,
        s3_client=sess.client("s3", region_name=region),
        region=region,
    )

    vpc_id, subnet_ids = _discover_default_vpc_and_subnets(sess.client("ec2", region_name=region))
    plan = build_ecs_deploy_plan(
        env=env,
        region=region,
        account_id=account_id,
        vpc_id=vpc_id,
        subnet_ids=subnet_ids,
        ingress_cidr=ingress_cidr,
        desired_count=desired_count,
    )

    _ensure_ecr_and_push_image(
        ecr_client=sess.client("ecr", region_name=region),
        account_id=account_id,
        region=region,
        repo_name=plan["ecr_repository"],
        image_uri=plan["image_uri"],
    )

    param_overrides = [f"{k}={v}" for k, v in plan["parameters"].items()]
    subprocess.run(
        [
            "aws",
            "cloudformation",
            "deploy",
            "--region",
            region,
            "--stack-name",
            plan["stack_name"],
            "--template-file",
            plan["template_path"],
            "--capabilities",
            "CAPABILITY_NAMED_IAM",
            "--parameter-overrides",
            *param_overrides,
        ],
        check=True,
    )

    cfn = sess.client("cloudformation", region_name=region)
    stack_desc = cfn.describe_stacks(StackName=plan["stack_name"])["Stacks"][0]
    outputs = {o["OutputKey"]: o["OutputValue"] for o in stack_desc.get("Outputs", [])}
    viewer_url = outputs.get("ViewerUrl", "")

    if desired_count > 0 and viewer_url:
        ecs = sess.client("ecs", region_name=region)
        ecs.get_waiter("services_stable").wait(
            cluster=outputs["ClusterName"],
            services=[outputs["ServiceName"]],
        )
        health_url = f"{viewer_url.rstrip('/')}/_stcore/health"
        deadline = time.monotonic() + 90.0
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen(health_url, timeout=5) as resp:
                    if resp.status == 200:
                        break
            except Exception:
                time.sleep(3.0)

    return {
        "dry_run": False,
        "stack_name": plan["stack_name"],
        "image_uri": plan["image_uri"],
        "viewer_url": viewer_url,
        "outputs": outputs,
    }


def teardown_ecs_stack(
    *,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    session: boto3.Session | None = None,
) -> dict[str, Any]:
    """Delete CloudFormation ECS+ALB stack, empty & delete ECR repo, and run resource teardown."""
    sess = session or boto3.Session(region_name=region)
    cfn = sess.client("cloudformation", region_name=region)
    ecr = sess.client("ecr", region_name=region)
    stack = cfn_stack_name(env)
    repo = ecr_repo_name(env)

    stack_deleted = False
    try:
        cfn.describe_stacks(StackName=stack)
        cfn.delete_stack(StackName=stack)
        cfn.get_waiter("stack_delete_complete").wait(StackName=stack)
        stack_deleted = True
    except ClientError as exc:
        if "does not exist" not in str(exc):
            raise

    repo_deleted = False
    try:
        ecr.delete_repository(repositoryName=repo, force=True)
        repo_deleted = True
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") != "RepositoryNotFoundException":
            raise

    audit = audit_and_teardown(env=env, region=region, teardown=True, dry_run=False, session=sess)
    return {
        "stack_name": stack,
        "stack_deleted": stack_deleted,
        "ecr_repository": repo,
        "repo_deleted": repo_deleted,
        "resource_audit": audit,
    }


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="deploy_ecs",
        description="Deploy or tear down the ECS Fargate + ALB Factorio Streamlit stack.",
    )
    parser.add_argument("--env", default=DEFAULT_ENV)
    parser.add_argument("--region", default=AWS_REGION)
    parser.add_argument("--ingress-cidr", default="0.0.0.0/0")
    parser.add_argument("--desired-count", type=int, default=1)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--teardown", action="store_true")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    if args.teardown:
        res = teardown_ecs_stack(env=args.env, region=args.region)
    else:
        res = deploy_viewer_to_ecs(
            env=args.env,
            region=args.region,
            ingress_cidr=args.ingress_cidr,
            desired_count=args.desired_count,
            dry_run=args.dry_run,
        )
    print(json.dumps(res, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())

