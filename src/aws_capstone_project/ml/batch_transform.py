"""Upload model.tar.gz + 715 test images and execute 1x SageMaker Batch Transform (P3)."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

import boto3

from aws_capstone_project.config import AWS_REGION


def run_batch_transform(
    bucket: str,
    role_arn: str,
    model_tar_path: Path,
    test_images_dir: Path,
    job_name: str,
    image_uri: str,
    region: str = AWS_REGION,
) -> dict[str, Any]:
    """Upload artifacts to S3, create SageMaker Model, run ml.m5.large Batch Transform."""
    s3 = boto3.client("s3", region_name=region)
    sm = boto3.client("sagemaker", region_name=region)

    model_s3_key = f"models/{job_name}/model.tar.gz"
    s3.upload_file(str(model_tar_path), bucket, model_s3_key)
    model_data_url = f"s3://{bucket}/{model_s3_key}"

    uploaded = 0
    for img_path in sorted(test_images_dir.rglob("*")):
        if img_path.is_file() and img_path.suffix.lower() in {".jpeg", ".jpg", ".png"}:
            rel = img_path.relative_to(test_images_dir).as_posix()
            s3.upload_file(str(img_path), bucket, f"images/test/{rel}")
            uploaded += 1

    sm.create_model(
        ModelName=job_name,
        PrimaryContainer={"Image": image_uri, "ModelDataUrl": model_data_url},
        ExecutionRoleArn=role_arn,
    )
    output_s3_uri = f"s3://{bucket}/models/{job_name}/predictions/"
    sm.create_transform_job(
        TransformJobName=job_name,
        ModelName=job_name,
        TransformInput={
            "DataSource": {
                "S3DataSource": {
                    "S3DataType": "S3Prefix",
                    "S3Uri": f"s3://{bucket}/images/test/",
                }
            },
            "ContentType": "image/jpeg",
        },
        TransformOutput={"S3OutputPath": output_s3_uri},
        TransformResources={"InstanceType": "ml.m5.large", "InstanceCount": 1},
    )

    while True:
        desc = sm.describe_transform_job(TransformJobName=job_name)
        status = desc["TransformJobStatus"]
        if status in {"Completed", "Failed", "Stopped"}:
            break
        time.sleep(15)

    return {
        "job_name": job_name,
        "status": status,
        "uploaded_images": uploaded,
        "output_s3_uri": output_s3_uri,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run 1x SageMaker Batch Transform (P3).")
    parser.add_argument("--bucket", required=True)
    parser.add_argument("--role-arn", required=True)
    parser.add_argument("--model-tar", type=Path, required=True)
    parser.add_argument("--test-images-dir", type=Path, required=True)
    parser.add_argument("--job-name", default="rcia-resnet18-batch")
    parser.add_argument("--image-uri", required=True)
    parser.add_argument("--region", default=AWS_REGION)
    args = parser.parse_args(argv)
    res = run_batch_transform(
        bucket=args.bucket,
        role_arn=args.role_arn,
        model_tar_path=args.model_tar,
        test_images_dir=args.test_images_dir,
        job_name=args.job_name,
        image_uri=args.image_uri,
        region=args.region,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "Completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
