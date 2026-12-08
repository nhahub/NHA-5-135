"""SageMaker Batch Transform inference handler for ResNet18 defect scoring (REV-06)."""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Any

from PIL import Image


def load_metadata(model_dir: str | Path) -> dict[str, Any]:
    """Load persisted class_to_idx['def_front'] and threshold from metadata.json."""
    meta_path = Path(model_dir) / "metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if "def_front_idx" not in meta:
        class_to_idx = meta.get("class_to_idx", {})
        if "def_front" not in class_to_idx:
            raise KeyError("metadata.json must define class_to_idx['def_front'] or def_front_idx")
        meta["def_front_idx"] = int(class_to_idx["def_front"])
    if "threshold" not in meta:
        raise KeyError("metadata.json must persist the validation-tuned threshold")
    return meta


def score_probabilities(probs: list[float], meta: dict[str, Any]) -> dict[str, Any]:
    """Extract defect probability using explicit def_front_idx and apply threshold."""
    def_idx = int(meta["def_front_idx"])
    threshold = float(meta["threshold"])
    defect_score = float(probs[def_idx])
    predicted_label = "def_front" if defect_score >= threshold else "ok_front"
    return {
        "defect_score": defect_score,
        "predicted_label": predicted_label,
        "threshold": threshold,
        "model_version": str(meta.get("model_version", "resnet18-v1")),
    }


def model_fn(model_dir: str) -> dict[str, Any]:  # pragma: no cover - requires torch in SageMaker container
    """Load ResNet18 state_dict and metadata.json without internet weight downloads."""
    import torch
    from torchvision import models

    meta = load_metadata(model_dir)
    model = models.resnet18(weights=None)
    model.fc = torch.nn.Linear(model.fc.in_features, len(meta["class_to_idx"]))
    state = torch.load(Path(model_dir) / "model.pth", map_location="cpu", weights_only=True)
    model.load_state_dict(state)
    model.eval()
    return {"model": model, "meta": meta}


def input_fn(request_body: bytes, content_type: str = "image/jpeg") -> Any:  # pragma: no cover
    """Decode raw grayscale/RGB image bytes into a normalized 300x300 tensor."""
    from torchvision import transforms

    img = Image.open(io.BytesIO(request_body)).convert("RGB")
    tf = transforms.Compose(
        [
            transforms.Resize((300, 300)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ]
    )
    return tf(img).unsqueeze(0)


def predict_fn(input_data: Any, model_bundle: dict[str, Any]) -> dict[str, Any]:  # pragma: no cover
    """Run forward pass and convert logits to calibrated defect prediction."""
    import torch

    with torch.no_grad():
        logits = model_bundle["model"](input_data)
        probs = torch.softmax(logits, dim=1)[0].tolist()
    return score_probabilities(probs, model_bundle["meta"])


def output_fn(prediction: dict[str, Any], accept: str = "application/json") -> tuple[str, str]:
    """Serialize prediction dictionary as JSON."""
    return json.dumps(prediction), "application/json"
