"""Pre-fault Simulator Ground-Truth Manifest persistence and OBJ-2 linkage evaluator."""

from __future__ import annotations

import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import pandas as pd

from aws_capstone_project.config import CHANNELS


@dataclass(frozen=True)
class ChannelOracleStats:
    """Exact pre-fault channel summary stats (ddof=1) for one part window."""

    mean: float | None
    max: float | None
    std: float | None
    count: int
    expected_count: int


@dataclass(frozen=True)
class PartOracleRecord:
    """Pre-fault ground-truth record emitted before any fault injection."""

    run_id: str
    part_id: str
    batch_id: str
    ts_enter: float
    ts_exit: float
    parts_since_maintenance: int
    is_defect: bool
    image_key: str
    defect_score: float
    predicted_label: str
    model_version: str
    channel_stats: dict[str, ChannelOracleStats]

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "part_id": self.part_id,
            "batch_id": self.batch_id,
            "ts_enter": self.ts_enter,
            "ts_exit": self.ts_exit,
            "parts_since_maintenance": self.parts_since_maintenance,
            "is_defect": self.is_defect,
            "image_key": self.image_key,
            "defect_score": self.defect_score,
            "predicted_label": self.predicted_label,
            "model_version": self.model_version,
            "channel_stats": {
                ch: asdict(stats) for ch, stats in self.channel_stats.items()
            },
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> PartOracleRecord:
        channel_stats = {
            ch: ChannelOracleStats(
                mean=float(s["mean"]) if s["mean"] is not None else None,
                max=float(s["max"]) if s["max"] is not None else None,
                std=float(s["std"]) if s["std"] is not None else None,
                count=int(s["count"]),
                expected_count=int(s["expected_count"]),
            )
            for ch, s in data["channel_stats"].items()
        }
        return cls(
            run_id=str(data["run_id"]),
            part_id=str(data["part_id"]),
            batch_id=str(data["batch_id"]),
            ts_enter=float(data["ts_enter"]),
            ts_exit=float(data["ts_exit"]),
            parts_since_maintenance=int(data["parts_since_maintenance"]),
            is_defect=bool(data["is_defect"]),
            image_key=str(data["image_key"]),
            defect_score=float(data["defect_score"]),
            predicted_label=str(data["predicted_label"]),
            model_version=str(data["model_version"]),
            channel_stats=channel_stats,
        )


def write_manifest_jsonl(records: Sequence[PartOracleRecord], path: str | Path) -> Path:
    """Persist pre-fault PartOracleRecord sequence as JSONL."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(r.to_dict(), sort_keys=True) for r in records]
    out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return out_path


def read_manifest_jsonl(path: str | Path) -> list[PartOracleRecord]:
    """Load PartOracleRecord list from a JSONL manifest file."""
    text = Path(path).read_text(encoding="utf-8")
    records: list[PartOracleRecord] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        records.append(PartOracleRecord.from_dict(json.loads(stripped)))
    return records


def _is_missing(val: Any) -> bool:
    if val is None:
        return True
    if isinstance(val, float) and math.isnan(val):
        return True
    try:
        return bool(pd.isna(val))
    except (TypeError, ValueError):
        return False


def _float_match(expected: float | None, observed: Any, abs_tol: float) -> bool:
    if expected is None:
        return _is_missing(observed)
    if _is_missing(observed):
        return False
    return math.isclose(float(expected), float(observed), rel_tol=0.0, abs_tol=abs_tol)


def evaluate_linkage(
    manifest: Sequence[PartOracleRecord],
    joined: pd.DataFrame | Sequence[Mapping[str, Any]],
    abs_tol: float = 1e-9,
) -> dict[str, Any]:
    """Evaluate OBJ-2 part-to-data linkage precision, recall, and ddof=1 stat fidelity."""
    if isinstance(joined, pd.DataFrame):
        rows: list[dict[str, Any]] = joined.to_dict(orient="records")
    else:
        rows = [dict(r) for r in joined]

    expected_by_part: dict[str, PartOracleRecord] = {r.part_id: r for r in manifest}
    observed_by_part: dict[str, dict[str, Any]] = {}
    duplicate_part_rows = 0
    for row in rows:
        pid = str(row["part_id"])
        if pid in observed_by_part:
            duplicate_part_rows += 1
        observed_by_part[pid] = row

    expected_keys = set(expected_by_part.keys())
    observed_keys = set(observed_by_part.keys())
    matched_keys = sorted(expected_keys & observed_keys)
    missing_parts = sorted(expected_keys - observed_keys)
    extra_parts = sorted(observed_keys - expected_keys)

    precision = len(matched_keys) / len(rows) if rows else (1.0 if not expected_keys else 0.0)
    recall = len(matched_keys) / len(expected_keys) if expected_keys else 1.0

    attr_mismatches: list[dict[str, Any]] = []
    stat_mismatches: list[dict[str, Any]] = []
    exact_stat_matches = 0
    total_stat_checks = 0

    for pid in matched_keys:
        exp = expected_by_part[pid]
        obs = observed_by_part[pid]

        if str(obs.get("batch_id")) != exp.batch_id:
            attr_mismatches.append({"part_id": pid, "field": "batch_id", "expected": exp.batch_id, "observed": obs.get("batch_id")})
        if str(obs.get("image_key")) != exp.image_key:
            attr_mismatches.append({"part_id": pid, "field": "image_key", "expected": exp.image_key, "observed": obs.get("image_key")})
        if str(obs.get("predicted_label")) != exp.predicted_label:
            attr_mismatches.append({"part_id": pid, "field": "predicted_label", "expected": exp.predicted_label, "observed": obs.get("predicted_label")})
        if str(obs.get("model_version")) != exp.model_version:
            attr_mismatches.append({"part_id": pid, "field": "model_version", "expected": exp.model_version, "observed": obs.get("model_version")})
        if int(obs.get("parts_since_maintenance", -1)) != exp.parts_since_maintenance:
            attr_mismatches.append({"part_id": pid, "field": "parts_since_maintenance", "expected": exp.parts_since_maintenance, "observed": obs.get("parts_since_maintenance")})
        if not _float_match(exp.defect_score, obs.get("defect_score"), abs_tol):
            attr_mismatches.append({"part_id": pid, "field": "defect_score", "expected": exp.defect_score, "observed": obs.get("defect_score")})
        if not _float_match(exp.ts_enter, obs.get("ts_enter"), abs_tol):
            attr_mismatches.append({"part_id": pid, "field": "ts_enter", "expected": exp.ts_enter, "observed": obs.get("ts_enter")})
        if not _float_match(exp.ts_exit, obs.get("ts_exit"), abs_tol):
            attr_mismatches.append({"part_id": pid, "field": "ts_exit", "expected": exp.ts_exit, "observed": obs.get("ts_exit")})

        for ch in CHANNELS:
            exp_ch = exp.channel_stats[ch]
            for stat_name in ("mean", "max", "std"):
                total_stat_checks += 1
                exp_val = getattr(exp_ch, stat_name)
                obs_val = obs.get(f"{ch}_{stat_name}")
                if _float_match(exp_val, obs_val, abs_tol):
                    exact_stat_matches += 1
                else:
                    stat_mismatches.append(
                        {
                            "part_id": pid,
                            "channel": ch,
                            "stat": stat_name,
                            "expected": exp_val,
                            "observed": obs_val,
                        }
                    )
            for int_name in ("count", "expected_count"):
                total_stat_checks += 1
                exp_int = int(getattr(exp_ch, int_name))
                obs_raw = obs.get(f"{ch}_{int_name}")
                obs_int = None if _is_missing(obs_raw) else int(obs_raw)
                if obs_int == exp_int:
                    exact_stat_matches += 1
                else:
                    stat_mismatches.append(
                        {
                            "part_id": pid,
                            "channel": ch,
                            "stat": int_name,
                            "expected": exp_int,
                            "observed": obs_int,
                        }
                    )

    linkage_ok = (
        math.isclose(precision, 1.0, rel_tol=0.0, abs_tol=1e-12)
        and math.isclose(recall, 1.0, rel_tol=0.0, abs_tol=1e-12)
        and duplicate_part_rows == 0
        and len(missing_parts) == 0
        and len(extra_parts) == 0
        and len(attr_mismatches) == 0
        and len(stat_mismatches) == 0
    )

    return {
        "linkage_ok": linkage_ok,
        "precision": precision,
        "recall": recall,
        "expected_parts": len(expected_keys),
        "observed_rows": len(rows),
        "matched_parts": len(matched_keys),
        "duplicate_part_rows": duplicate_part_rows,
        "missing_parts_count": len(missing_parts),
        "extra_parts_count": len(extra_parts),
        "attr_mismatches_count": len(attr_mismatches),
        "stat_mismatches_count": len(stat_mismatches),
        "exact_stat_matches": exact_stat_matches,
        "total_stat_checks": total_stat_checks,
        "abs_tol": abs_tol,
        "attr_mismatches_sample": attr_mismatches[:20],
        "stat_mismatches_sample": stat_mismatches[:20],
    }


__all__ = [
    "ChannelOracleStats",
    "PartOracleRecord",
    "evaluate_linkage",
    "read_manifest_jsonl",
    "write_manifest_jsonl",
]
