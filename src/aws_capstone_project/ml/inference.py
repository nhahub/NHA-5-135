"""Self-contained SageMaker PyTorch inference handler for Casting ResNet18.

CRITICAL: This file MUST have ZERO imports from `aws_capstone_project` so it can
be packaged verbatim as `code/inference.py` inside `model.tar.gz` for SageMaker
PyTorch Inference containers.
"""

from __future__ import annotations

import base64
import io
import json
import shutil
import tarfile
import tempfile
import time
from pathlib import Path
from typing import Any

import numpy as np
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def _build_transform(image_size: int = 224) -> transforms.Compose:
    return transforms.Compose(
        [
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
        ]
    )


def model_fn(model_dir: str) -> dict[str, Any]:
    """Load ResNet18(weights=None) state_dict and metadata.json on CPU."""
    base = Path(model_dir)
    meta_path = base / "metadata.json"
    if not meta_path.exists() and (base / "code" / "metadata.json").exists():
        meta_path = base / "code" / "metadata.json"
    if not meta_path.exists():
        raise FileNotFoundError(f"metadata.json not found in {model_dir}")

    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    class_to_idx: dict[str, int] = metadata["class_to_idx"]
    if "def_front" not in class_to_idx:
        raise KeyError("metadata.json class_to_idx missing 'def_front' key")

    defect_idx = int(class_to_idx["def_front"])
    ok_idx = int(class_to_idx.get("ok_front", 1 - defect_idx))
    threshold = float(metadata.get("threshold", 0.5))
    model_version = str(metadata.get("model_version", "resnet18-casting-v1"))
    image_size = int(metadata.get("image_size", 224))

    weights_path = base / "model_state_dict.pt"
    if not weights_path.exists():
        for candidate in ("model.pt", "model.pth", "model_state_dict.pth"):
            if (base / candidate).exists():
                weights_path = base / candidate
                break
    if not weights_path.exists():
        raise FileNotFoundError(f"model_state_dict.pt not found in {model_dir}")

    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_to_idx))
    try:
        state_dict = torch.load(weights_path, map_location="cpu", weights_only=True)
    except TypeError:
        state_dict = torch.load(weights_path, map_location="cpu")
    model.load_state_dict(state_dict)
    model.eval()

    return {
        "model": model,
        "class_to_idx": class_to_idx,
        "defect_idx": defect_idx,
        "ok_idx": ok_idx,
        "threshold": threshold,
        "model_version": model_version,
        "image_size": image_size,
        "transform": _build_transform(image_size=image_size),
    }


def input_fn(
    request_body: bytes | str, content_type: str = "application/x-image"
) -> dict[str, Any]:
    """Decode SageMaker request payloads (x-image or JSON base64) into RGB PIL image."""
    ctype = (content_type or "application/x-image").split(";")[0].strip().lower()

    if ctype in ("application/x-image", "image/png", "image/jpeg", "image/jpg"):
        raw = request_body.encode("latin-1") if isinstance(request_body, str) else bytes(request_body)
        return {"image": Image.open(io.BytesIO(raw)).convert("RGB"), "image_key": None}

    if ctype == "application/json":
        text = request_body.decode("utf-8") if isinstance(request_body, (bytes, bytearray)) else str(request_body)
        payload = json.loads(text)
        b64 = payload.get("image_base64") or payload.get("image_b64") or payload.get("body")
        if b64 is None:
            raise ValueError("JSON payload must include 'image_base64' (or 'image_b64'/'body').")
        raw_img = base64.b64decode(b64)
        return {"image": Image.open(io.BytesIO(raw_img)).convert("RGB"), "image_key": payload.get("image_key")}

    raise ValueError(f"Unsupported content_type: {content_type!r}")


def predict_fn(input_data: dict[str, Any], model_bundle: dict[str, Any]) -> dict[str, Any]:
    """Run CPU inference and apply metadata threshold to defect class probability."""
    if "image" not in input_data:
        raise ValueError("input_data must contain 'image'.")
    model: nn.Module = model_bundle["model"]
    defect_idx: int = model_bundle["defect_idx"]
    threshold: float = model_bundle["threshold"]
    x = model_bundle["transform"](input_data["image"]).unsqueeze(0)

    with torch.no_grad():
        probs = torch.softmax(model(x), dim=1)[0]

    defect_score = float(probs[defect_idx].item())
    result: dict[str, Any] = {
        "defect_score": defect_score,
        "predicted_label": "def_front" if defect_score >= threshold else "ok_front",
        "threshold": threshold,
        "model_version": model_bundle["model_version"],
    }
    if input_data.get("image_key") is not None:
        result["image_key"] = input_data["image_key"]
    return result


def output_fn(prediction: dict[str, Any], accept: str = "application/json") -> tuple[str, str]:
    """Serialize prediction dictionary as JSON."""
    accept_clean = (accept or "application/json").split(";")[0].strip().lower()
    if accept_clean not in ("application/json", "*/*", ""):
        raise ValueError(f"Unsupported accept type: {accept!r}")
    return json.dumps(prediction), "application/json"


def run_local_cpu_smoke_test(tmp_dir: Path | str | None = None) -> dict[str, Any]:
    """Package a synthetic model.tar.gz and verify full CPU inference contract."""
    cleanup_dir: tempfile.TemporaryDirectory[str] | None = None
    if tmp_dir is None:
        cleanup_dir = tempfile.TemporaryDirectory(prefix="rcia_infer_smoke_")
        work_dir = Path(cleanup_dir.name)
    else:
        work_dir = Path(tmp_dir)
        work_dir.mkdir(parents=True, exist_ok=True)

    try:
        stage_dir = work_dir / "stage"
        code_dir = stage_dir / "code"
        extract_dir = work_dir / "extracted"
        code_dir.mkdir(parents=True, exist_ok=True)
        extract_dir.mkdir(parents=True, exist_ok=True)

        torch.manual_seed(42)
        model = models.resnet18(weights=None)
        model.fc = nn.Linear(model.fc.in_features, 2)
        torch.save(model.state_dict(), stage_dir / "model_state_dict.pt")

        metadata = {
            "class_to_idx": {"def_front": 0, "ok_front": 1},
            "threshold": 0.5,
            "model_version": "smoke-test-v1",
            "image_size": 224,
        }
        (stage_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
        shutil.copy2(Path(__file__).resolve(), code_dir / "inference.py")

        tar_path = work_dir / "model.tar.gz"
        with tarfile.open(tar_path, "w:gz") as tar:
            tar.add(stage_dir / "model_state_dict.pt", arcname="model_state_dict.pt")
            tar.add(stage_dir / "metadata.json", arcname="metadata.json")
            tar.add(code_dir / "inference.py", arcname="code/inference.py")

        with tarfile.open(tar_path, "r:gz") as tar:
            tar.extractall(extract_dir, filter="data")

        rng = np.random.default_rng(42)
        arr = rng.integers(0, 256, size=(300, 300), dtype=np.uint8)
        png_buf = io.BytesIO()
        Image.fromarray(arr, mode="L").save(png_buf, format="PNG")
        png_bytes = png_buf.getvalue()
        json_payload = json.dumps(
            {
                "image_key": "def_front/smoke_001.png",
                "image_base64": base64.b64encode(png_bytes).decode("ascii"),
            }
        )

        t0 = time.perf_counter()
        bundle = model_fn(str(extract_dir))
        outputs: dict[str, Any] = {}
        for ctype, payload in (("application/x-image", png_bytes), ("application/json", json_payload)):
            pred = predict_fn(input_fn(payload, content_type=ctype), bundle)
            body_str, resp_ctype = output_fn(pred, accept="application/json")
            decoded = json.loads(body_str)
            assert resp_ctype == "application/json"
            assert 0.0 <= float(decoded["defect_score"]) <= 1.0
            assert decoded["predicted_label"] in {"def_front", "ok_front"}
            outputs[ctype] = decoded

        return {
            "passed": True,
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            "tar_path": str(tar_path),
            "outputs": outputs,
        }
    finally:
        if cleanup_dir is not None:
            cleanup_dir.cleanup()
