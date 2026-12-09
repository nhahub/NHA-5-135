"""Offline tests for REV-06 leakage audit, Kaggle notebook hygiene, CPU inference.py, and Batch Transform."""

from __future__ import annotations

import ast
import json
import tarfile
from datetime import datetime, timezone
from pathlib import Path

import boto3
import numpy as np
import torch
import torch.nn as nn
from botocore.stub import Stubber
from moto import mock_aws
from PIL import Image
from torchvision import models

from aws_capstone_project.ml.batch_transform import (
    consolidate_transform_outputs,
    run_batch_transform_job,
    upload_model_and_test_images,
)
from aws_capstone_project.ml.inference import (
    input_fn,
    model_fn,
    output_fn,
    predict_fn,
    run_local_cpu_smoke_test,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_kaggle_notebook_has_zero_aws_creds_or_boto3() -> None:
    nb_path = REPO_ROOT / "notebooks" / "p1_kaggle_resnet18.ipynb"
    assert nb_path.is_file()
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    code_cells = [
        "".join(c.get("source", []))
        for c in nb.get("cells", [])
        if c.get("cell_type") == "code"
    ]
    full_code = "\n".join(code_cells)
    lower_code = full_code.lower()

    for forbidden in (
        "boto3",
        "botocore",
        "aws_access_key_id",
        "aws_secret_access_key",
        "aws_session_token",
        "akia",
    ):
        assert forbidden not in lower_code, f"Forbidden token {forbidden!r} found in Kaggle notebook"

    assert 'class_to_idx["def_front"]' in full_code
    assert "resnet18(weights=None)" in full_code
    assert "512" in full_code  # explicitly guards against 512x512 directory


def test_inference_py_is_self_contained_and_cpu_smoke_passes(tmp_path: Path) -> None:
    infer_path = REPO_ROOT / "src" / "aws_capstone_project" / "ml" / "inference.py"
    source = infer_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert not alias.name.startswith("aws_capstone_project")
        elif isinstance(node, ast.ImportFrom) and node.module:
            assert not node.module.startswith("aws_capstone_project")

    smoke = run_local_cpu_smoke_test(tmp_path / "smoke")
    assert smoke["passed"] is True
    assert Path(smoke["tar_path"]).is_file()
    assert set(smoke["outputs"].keys()) == {
        "application/x-image",
        "application/json",
    }

    # Explicit check: non-alphabetical class_to_idx (def_front=1, ok_front=0) uses class_to_idx["def_front"]
    custom_dir = tmp_path / "custom_model"
    custom_dir.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(7)
    m = models.resnet18(weights=None)
    m.fc = nn.Linear(m.fc.in_features, 2)
    torch.save(m.state_dict(), custom_dir / "model_state_dict.pt")
    (custom_dir / "metadata.json").write_text(
        json.dumps(
            {
                "class_to_idx": {"ok_front": 0, "def_front": 1},
                "threshold": 0.42,
                "model_version": "custom-idx-v1",
                "image_size": 224,
            }
        ),
        encoding="utf-8",
    )
    bundle = model_fn(str(custom_dir))
    assert bundle["defect_idx"] == 1
    assert bundle["ok_idx"] == 0

    arr = np.full((300, 300), 128, dtype=np.uint8)
    import io

    buf = io.BytesIO()
    Image.fromarray(arr, mode="L").save(buf, format="PNG")
    pred = predict_fn(input_fn(buf.getvalue(), "application/x-image"), bundle)
    body, ctype = output_fn(pred)
    assert ctype == "application/json"
    decoded = json.loads(body)
    assert decoded["threshold"] == 0.42
    assert 0.0 <= decoded["defect_score"] <= 1.0


@mock_aws
def test_batch_transform_upload_job_and_consolidation(
    tmp_path: Path, dummy_session: boto3.Session
) -> None:
    s3 = dummy_session.client("s3", region_name="us-east-1")
    bucket = "rcia-dev-123456789012-data"
    s3.create_bucket(Bucket=bucket)

    # Create synthetic model.tar.gz + 4 test images (2 def_front, 2 ok_front)
    model_tar = tmp_path / "model.tar.gz"
    dummy_file = tmp_path / "metadata.json"
    dummy_file.write_text("{}", encoding="utf-8")
    with tarfile.open(model_tar, "w:gz") as tar:
        tar.add(dummy_file, arcname="metadata.json")

    img_root = tmp_path / "test_images"
    for label, names in (
        ("def_front", ["cast_def_1.png", "cast_def_2.png"]),
        ("ok_front", ["cast_ok_1.png", "cast_ok_2.png"]),
    ):
        sub = img_root / label
        sub.mkdir(parents=True, exist_ok=True)
        for name in names:
            Image.new("L", (300, 300), color=100).save(sub / name)

    up_info = upload_model_and_test_images(
        s3_client=s3,
        bucket=bucket,
        model_tar_path=model_tar,
        test_images_dir=img_root,
        model_version="v-test-1",
    )
    assert up_info["uploaded_image_count"] == 4
    assert up_info["model_s3_uri"] == f"s3://{bucket}/models/v-test-1/model.tar.gz"

    # Stub SageMaker create_model -> create_transform_job -> describe_transform_job
    sm = dummy_session.client("sagemaker", region_name="us-east-1")
    sm_stub = Stubber(sm)
    role_arn = "arn:aws:iam::123456789012:role/rcia-dev-sagemaker-exec-role"
    image_uri = "763104351884.dkr.ecr.us-east-1.amazonaws.com/pytorch-inference:2.5.1-cpu-py311-ubuntu22.04-sagemaker"
    sm_stub.add_response(
        "create_model",
        {"ModelArn": "arn:aws:sagemaker:us-east-1:123456789012:model/rcia-dev-resnet18"},
        expected_params={
            "ModelName": "rcia-dev-resnet18",
            "ExecutionRoleArn": role_arn,
            "PrimaryContainer": {
                "Image": image_uri,
                "ModelDataUrl": up_info["model_s3_uri"],
                "Environment": {"SAGEMAKER_PROGRAM": "inference.py"},
            },
        },
    )
    sm_stub.add_response(
        "create_transform_job",
        {"TransformJobArn": "arn:aws:sagemaker:us-east-1:123456789012:transform-job/rcia-dev-bt"},
        expected_params={
            "TransformJobName": "rcia-dev-bt",
            "ModelName": "rcia-dev-resnet18",
            "TransformInput": {
                "DataSource": {
                    "S3DataSource": {
                        "S3DataType": "S3Prefix",
                        "S3Uri": up_info["input_s3_uri"],
                    }
                },
                "ContentType": "application/x-image",
                "SplitType": "None",
            },
            "TransformOutput": {
                "S3OutputPath": f"s3://{bucket}/raw/batch_transform_out/",
                "Accept": "application/json",
                "AssembleWith": "None",
            },
            "TransformResources": {"InstanceType": "ml.m5.large", "InstanceCount": 1},
        },
    )
    now = datetime(2026, 12, 8, 12, 0, 0, tzinfo=timezone.utc)
    sm_stub.add_response(
        "describe_transform_job",
        {
            "TransformJobName": "rcia-dev-bt",
            "TransformJobArn": "arn:aws:sagemaker:us-east-1:123456789012:transform-job/rcia-dev-bt",
            "TransformJobStatus": "Completed",
            "ModelName": "rcia-dev-resnet18",
            "TransformInput": {
                "DataSource": {"S3DataSource": {"S3DataType": "S3Prefix", "S3Uri": up_info["input_s3_uri"]}}
            },
            "TransformOutput": {"S3OutputPath": f"s3://{bucket}/raw/batch_transform_out/"},
            "TransformResources": {"InstanceType": "ml.m5.large", "InstanceCount": 1},
            "CreationTime": now,
        },
        expected_params={"TransformJobName": "rcia-dev-bt"},
    )

    with sm_stub:
        desc = run_batch_transform_job(
            sagemaker_client=sm,
            model_name="rcia-dev-resnet18",
            job_name="rcia-dev-bt",
            role_arn=role_arn,
            image_uri=image_uri,
            model_data_url=up_info["model_s3_uri"],
            input_s3_uri=up_info["input_s3_uri"],
            output_s3_uri=f"s3://{bucket}/raw/batch_transform_out/",
            poll_interval_sec=0.0,
        )
    assert desc["TransformJobStatus"] == "Completed"

    # Stage simulated Batch Transform .out files in moto S3 and consolidate
    fake_outputs = {
        "def_front/cast_def_1.png": {"defect_score": 0.94, "predicted_label": "def_front", "model_version": "v-test-1"},
        "def_front/cast_def_2.png": {"defect_score": 0.88, "predicted_label": "def_front", "model_version": "v-test-1"},
        "ok_front/cast_ok_1.png": {"defect_score": 0.05, "predicted_label": "ok_front", "model_version": "v-test-1"},
        "ok_front/cast_ok_2.png": {"defect_score": 0.12, "predicted_label": "ok_front", "model_version": "v-test-1"},
    }
    for img_key, payload in fake_outputs.items():
        s3.put_object(
            Bucket=bucket,
            Key=f"raw/batch_transform_out/{img_key}.out",
            Body=json.dumps(payload).encode("utf-8"),
        )

    consolidated = consolidate_transform_outputs(s3_client=s3, bucket=bucket)
    assert len(consolidated) == 4
    for entry in consolidated:
        assert set(entry.keys()) == {
            "image_key",
            "defect_score",
            "predicted_label",
            "true_label",
            "model_version",
        }
        assert entry["true_label"] == entry["image_key"].split("/")[0]

    cached_obj = json.loads(
        s3.get_object(Bucket=bucket, Key="raw/cached_715_scores.json")["Body"].read().decode("utf-8")
    )
    assert cached_obj == consolidated
