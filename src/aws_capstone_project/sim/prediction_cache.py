"""Dual-mode S3/local loader and deterministic synthetic fallback for 715 test scores."""

from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Literal

import boto3
import numpy as np

from aws_capstone_project.config import AWS_REGION

LabelType = Literal["def_front", "ok_front"]

SYNTHETIC_DEF_COUNT = 453
SYNTHETIC_OK_COUNT = 262
SYNTHETIC_TOTAL_COUNT = SYNTHETIC_DEF_COUNT + SYNTHETIC_OK_COUNT  # 715


@dataclass(frozen=True)
class CachedPrediction:
    """Single cached Batch Transform score entry."""

    image_key: str
    defect_score: float
    predicted_label: LabelType
    true_label: LabelType
    model_version: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class PredictionCache:
    """Class-conditional sampler over cached 715-image Batch Transform predictions."""

    def __init__(self, entries: Sequence[CachedPrediction]) -> None:
        if not entries:
            raise ValueError("PredictionCache requires at least one CachedPrediction entry")
        self.entries: list[CachedPrediction] = list(entries)
        self.def_front_entries: list[CachedPrediction] = [
            e for e in self.entries if e.true_label == "def_front"
        ]
        self.ok_front_entries: list[CachedPrediction] = [
            e for e in self.entries if e.true_label == "ok_front"
        ]
        if not self.def_front_entries or not self.ok_front_entries:
            raise ValueError(
                "PredictionCache must contain both 'def_front' and 'ok_front' true_label entries"
            )

    def __len__(self) -> int:
        return len(self.entries)

    @classmethod
    def from_records(cls, records: Sequence[dict[str, Any] | CachedPrediction]) -> PredictionCache:
        parsed: list[CachedPrediction] = []
        for item in records:
            if isinstance(item, CachedPrediction):
                parsed.append(item)
            else:
                true_lbl = item["true_label"]
                pred_lbl = item["predicted_label"]
                if true_lbl not in ("def_front", "ok_front"):
                    raise ValueError(f"Invalid true_label: {true_lbl!r}")
                if pred_lbl not in ("def_front", "ok_front"):
                    raise ValueError(f"Invalid predicted_label: {pred_lbl!r}")
                parsed.append(
                    CachedPrediction(
                        image_key=str(item["image_key"]),
                        defect_score=float(item["defect_score"]),
                        predicted_label=pred_lbl,
                        true_label=true_lbl,
                        model_version=str(item["model_version"]),
                    )
                )
        return cls(parsed)

    @classmethod
    def from_json_file(cls, path: str | Path) -> PredictionCache:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError(f"Expected JSON list in {path}, got {type(data).__name__}")
        return cls.from_records(data)

    @classmethod
    def from_s3(
        cls,
        bucket: str,
        key: str = "raw/cached_715_scores.json",
        s3_client: Any = None,
        region: str = AWS_REGION,
    ) -> PredictionCache:
        client = s3_client or boto3.client("s3", region_name=region)
        resp = client.get_object(Bucket=bucket, Key=key)
        raw_bytes = resp["Body"].read()
        data = json.loads(raw_bytes.decode("utf-8"))
        if not isinstance(data, list):
            raise ValueError(f"Expected JSON list in s3://{bucket}/{key}")
        return cls.from_records(data)

    @classmethod
    def from_synthetic_715(
        cls,
        seed: int = 42,
        model_version: str = "resnet18-synthetic-v1",
        threshold: float = 0.5,
    ) -> PredictionCache:
        """Deterministic offline fallback: 453 def_front + 262 ok_front with OBJ-1 separation."""
        rng = np.random.default_rng(seed)
        entries: list[CachedPrediction] = []

        # 453 true def_front: 446 high scores (TP) + 7 near-threshold misses (FN) -> Recall ~ 0.985
        fn_indices = set(rng.choice(SYNTHETIC_DEF_COUNT, size=7, replace=False).tolist())
        for idx in range(SYNTHETIC_DEF_COUNT):
            if idx in fn_indices:
                score = float(np.round(rng.uniform(0.28, 0.48), 6))
            else:
                score = float(np.round(rng.beta(14.0, 1.2), 6))
                score = min(0.9999, max(0.75, score))
            pred_label: LabelType = "def_front" if score >= threshold else "ok_front"
            entries.append(
                CachedPrediction(
                    image_key=f"def_front/cast_def_0_{idx + 1:04d}.jpeg",
                    defect_score=score,
                    predicted_label=pred_label,
                    true_label="def_front",
                    model_version=model_version,
                )
            )

        # 262 true ok_front: 260 low scores (TN) + 2 false positives (FP) -> FPR ~ 0.0076 <= 0.02
        fp_indices = set(rng.choice(SYNTHETIC_OK_COUNT, size=2, replace=False).tolist())
        for idx in range(SYNTHETIC_OK_COUNT):
            if idx in fp_indices:
                score = float(np.round(rng.uniform(0.52, 0.70), 6))
            else:
                score = float(np.round(rng.beta(1.2, 16.0), 6))
                score = min(0.25, max(0.0001, score))
            pred_label = "def_front" if score >= threshold else "ok_front"
            entries.append(
                CachedPrediction(
                    image_key=f"ok_front/cast_ok_0_{idx + 1:04d}.jpeg",
                    defect_score=score,
                    predicted_label=pred_label,
                    true_label="ok_front",
                    model_version=model_version,
                )
            )

        return cls(entries)

    @classmethod
    def load(
        cls,
        source: str | Path | None = None,
        s3_client: Any = None,
        region: str = AWS_REGION,
        seed: int = 42,
    ) -> PredictionCache:
        """Load from s3:// URI, local file path, or fallback to deterministic synthetic 715."""
        if source is None:
            return cls.from_synthetic_715(seed=seed)
        source_str = str(source)
        if source_str.startswith("s3://"):
            remainder = source_str[len("s3://") :]
            bucket, _, key = remainder.partition("/")
            if not bucket or not key:
                raise ValueError(f"Invalid S3 URI for prediction cache: {source_str!r}")
            return cls.from_s3(bucket=bucket, key=key, s3_client=s3_client, region=region)
        return cls.from_json_file(source)

    def sample_for_part(self, is_defect: bool, rng: np.random.Generator) -> CachedPrediction:
        """Sample a cached prediction conditioned on true defect state."""
        pool = self.def_front_entries if is_defect else self.ok_front_entries
        idx = int(rng.integers(0, len(pool)))
        return pool[idx]

    def metrics_summary(self) -> dict[str, float | int]:
        """Compute offline OBJ-1 summary metrics on the loaded 715 entries."""
        tp = sum(1 for e in self.entries if e.true_label == "def_front" and e.predicted_label == "def_front")
        fp = sum(1 for e in self.entries if e.true_label == "ok_front" and e.predicted_label == "def_front")
        fn = sum(1 for e in self.entries if e.true_label == "def_front" and e.predicted_label == "ok_front")
        tn = sum(1 for e in self.entries if e.true_label == "ok_front" and e.predicted_label == "ok_front")
        precision = tp / (tp + fp) if (tp + fp) else 0.0
        recall = tp / (tp + fn) if (tp + fn) else 0.0
        fpr = fp / (fp + tn) if (fp + tn) else 0.0
        f1 = (2.0 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
        return {
            "total": len(self.entries),
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "tn": tn,
            "precision": precision,
            "recall": recall,
            "fpr": fpr,
            "f1": f1,
        }

    def to_json(self, path: str | Path) -> Path:
        out_path = Path(path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps([e.to_dict() for e in self.entries], indent=2),
            encoding="utf-8",
        )
        return out_path


__all__ = [
    "CachedPrediction",
    "LabelType",
    "PredictionCache",
    "SYNTHETIC_DEF_COUNT",
    "SYNTHETIC_OK_COUNT",
    "SYNTHETIC_TOTAL_COUNT",
]
