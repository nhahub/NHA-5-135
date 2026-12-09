"""SageMaker Batch Transform (ml.m5.large) orchestration & score consolidation."""

from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import boto3

from aws_capstone_project import config

VALID_IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
VALID_LABELS = ("def_front", "ok_front")


def upload_model_and_test_images(
    s3_client: Any,
    bucket: str,
    model_tar_path: Path,
    test_images_dir: Path,
    model_version: str = "resnet18-casting-v1",
) -> dict[str, Any]:
    """Upload model.tar.gz and 715 test images preserving class subfolders."""
    model_tar = Path(model_tar_path)
    if not model_tar.is_file():
        raise FileNotFoundError(f"model.tar.gz not found: {model_tar}")

    images_root = Path(test_images_dir)
    if not images_root.is_dir():
        raise FileNotFoundError(f"test_images_dir not found: {images_root}")

    model_key = f"models/{model_version}/model.tar.gz"
    s3_client.upload_file(str(model_tar), bucket, model_key)

    uploaded_keys: list[str] = []
    for label in VALID_LABELS:
        label_dir = images_root / label
        if not label_dir.is_dir():
            continue
        for img_path in sorted(label_dir.iterdir()):
            if img_path.is_file() and img_path.suffix.lower() in VALID_IMAGE_SUFFIXES:
                image_key = f"{label}/{img_path.name}"
                s3_key = f"images/test_715/{image_key}"
                s3_client.upload_file(str(img_path), bucket, s3_key)
                uploaded_keys.append(image_key)

    if not uploaded_keys:
        raise ValueError(
            f"No test images found under {images_root}/{{def_front,ok_front}}/"
        )

    return {
        "model_s3_uri": f"s3://{bucket}/{model_key}",
        "input_s3_uri": f"s3://{bucket}/images/test_715/",
        "uploaded_image_count": len(uploaded_keys),
        "image_keys": uploaded_keys,
    }


def run_batch_transform_job(
    sagemaker_client: Any,
    *,
    model_name: str,
    job_name: str,
    role_arn: str,
    image_uri: str,
    model_data_url: str,
    input_s3_uri: str,
    output_s3_uri: str,
    instance_type: str = "ml.m5.large",
    instance_count: int = 1,
    poll_interval_sec: float = 15.0,
    max_wait_sec: float = 3600.0,
) -> dict[str, Any]:
    """Create SageMaker model, launch ml.m5.large Batch Transform job, and poll."""
    sagemaker_client.create_model(
        ModelName=model_name,
        ExecutionRoleArn=role_arn,
        PrimaryContainer={
            "Image": image_uri,
            "ModelDataUrl": model_data_url,
            "Environment": {"SAGEMAKER_PROGRAM": "inference.py"},
        },
    )

    sagemaker_client.create_transform_job(
        TransformJobName=job_name,
        ModelName=model_name,
        TransformInput={
            "DataSource": {
                "S3DataSource": {
                    "S3DataType": "S3Prefix",
                    "S3Uri": input_s3_uri,
                }
            },
            "ContentType": "application/x-image",
            "SplitType": "None",
        },
        TransformOutput={
            "S3OutputPath": output_s3_uri,
            "Accept": "application/json",
            "AssembleWith": "None",
        },
        TransformResources={
            "InstanceType": instance_type,
            "InstanceCount": instance_count,
        },
    )

    deadline = time.monotonic() + max_wait_sec
    while True:
        desc = sagemaker_client.describe_transform_job(TransformJobName=job_name)
        status = desc["TransformJobStatus"]
        if status == "Completed":
            return desc
        if status in ("Failed", "Stopped"):
            reason = desc.get("FailureReason", "unknown")
            raise RuntimeError(
                f"Batch Transform job {job_name} ended with status={status}: {reason}"
            )
        if time.monotonic() >= deadline:
            raise TimeoutError(
                f"Batch Transform job {job_name} timed out after {max_wait_sec}s"
            )
        time.sleep(poll_interval_sec)


def consolidate_transform_outputs(
    s3_client: Any,
    bucket: str,
    output_prefix: str = "raw/batch_transform_out/",
    target_key: str = "raw/cached_715_scores.json",
    default_model_version: str = "resnet18-casting-v1",
) -> list[dict[str, Any]]:
    """Read all .out files from S3, reconstruct image_key/true_label, and cache JSON."""
    prefix = output_prefix.lstrip("/")
    if prefix and not prefix.endswith("/"):
        prefix = f"{prefix}/"

    paginator = s3_client.get_paginator("list_objects_v2")
    out_keys: list[str] = []
    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if key.endswith(".out"):
                out_keys.append(key)

    consolidated: list[dict[str, Any]] = []
    for key in sorted(out_keys):
        rel = key[len(prefix) :] if key.startswith(prefix) else key
        rel = rel.lstrip("/")
        if rel.endswith(".out"):
            rel = rel[: -len(".out")]

        parts = rel.split("/", 1)
        if len(parts) != 2 or parts[0] not in VALID_LABELS:
            raise ValueError(
                f"Cannot reconstruct <true_label>/<filename> from output key {key!r}"
            )
        true_label, filename = parts[0], parts[1]
        image_key = f"{true_label}/{filename}"

        resp = s3_client.get_object(Bucket=bucket, Key=key)
        payload = json.loads(resp["Body"].read().decode("utf-8"))

        entry = {
            "image_key": image_key,
            "defect_score": float(payload["defect_score"]),
            "predicted_label": str(payload["predicted_label"]),
            "true_label": true_label,
            "model_version": str(payload.get("model_version", default_model_version)),
        }
        consolidated.append(entry)

    consolidated.sort(key=lambda item: item["image_key"])

    s3_client.put_object(
        Bucket=bucket,
        Key=target_key,
        Body=json.dumps(consolidated, indent=2).encode("utf-8"),
        ContentType="application/json",
    )
    return consolidated


def run_batch_transform_pipeline(
    *,
    env: str = config.DEFAULT_ENV,
    region: str = config.AWS_REGION,
    model_tar_path: Path,
    test_images_dir: Path,
    image_uri: str | None = None,
    model_version: str = "resnet18-casting-v1",
    output_local_path: Path | None = None,
    poll_interval_sec: float = 15.0,
    session: boto3.Session | None = None,
) -> dict[str, Any]:
    """End-to-end P3 Batch Transform: upload -> transform -> consolidate in S3."""
    boto_sess = session or boto3.Session(region_name=region)
    sts = boto_sess.client("sts", region_name=region)
    s3 = boto_sess.client("s3", region_name=region)
    sm = boto_sess.client("sagemaker", region_name=region)

    account_id = sts.get_caller_identity()["Account"]
    bucket = config.bucket_name(env, account_id)
    role_arn = f"arn:aws:iam::{account_id}:role/{config.sagemaker_role_name(env)}"
    resolved_image_uri = config.get_sagemaker_image_uri(image_uri)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    model_name = f"rcia-{env}-resnet18-{stamp}"
    job_name = f"rcia-{env}-bt-{stamp}"

    upload_info = upload_model_and_test_images(
        s3_client=s3,
        bucket=bucket,
        model_tar_path=model_tar_path,
        test_images_dir=test_images_dir,
        model_version=model_version,
    )

    output_prefix = "raw/batch_transform_out/"
    output_s3_uri = f"s3://{bucket}/{output_prefix}"

    job_desc = run_batch_transform_job(
        sagemaker_client=sm,
        model_name=model_name,
        job_name=job_name,
        role_arn=role_arn,
        image_uri=resolved_image_uri,
        model_data_url=upload_info["model_s3_uri"],
        input_s3_uri=upload_info["input_s3_uri"],
        output_s3_uri=output_s3_uri,
        instance_type="ml.m5.large",
        instance_count=1,
        poll_interval_sec=poll_interval_sec,
    )

    scores = consolidate_transform_outputs(
        s3_client=s3,
        bucket=bucket,
        output_prefix=output_prefix,
        target_key="raw/cached_715_scores.json",
        default_model_version=model_version,
    )

    if output_local_path is not None:
        out_path = Path(output_local_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(scores, indent=2), encoding="utf-8")

    return {
        "bucket": bucket,
        "model_name": model_name,
        "job_name": job_name,
        "transform_job_status": job_desc.get("TransformJobStatus", "Completed"),
        "image_uri": resolved_image_uri,
        "uploaded_image_count": upload_info["uploaded_image_count"],
        "consolidated_count": len(scores),
        "cached_scores_s3_uri": f"s3://{bucket}/raw/cached_715_scores.json",
    }


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run SageMaker ml.m5.large Batch Transform over 715 Casting images."
    )
    parser.add_argument("--env", default=config.DEFAULT_ENV)
    parser.add_argument("--region", default=config.AWS_REGION)
    parser.add_argument("--model-tar", type=Path, required=True)
    parser.add_argument("--test-images-dir", type=Path, required=True)
    parser.add_argument("--image-uri", default=None)
    parser.add_argument("--model-version", default="resnet18-casting-v1")
    parser.add_argument("--output-local", type=Path, default=None)
    parser.add_argument("--poll-interval-sec", type=float, default=15.0)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = _parse_args(argv)
    result = run_batch_transform_pipeline(
        env=args.env,
        region=args.region,
        model_tar_path=args.model_tar,
        test_images_dir=args.test_images_dir,
        image_uri=args.image_uri,
        model_version=args.model_version,
        output_local_path=args.output_local,
        poll_interval_sec=args.poll_interval_sec,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
