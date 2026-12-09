"""Synthetic 1-2 page maintenance manual generator and S3/local uploader."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import boto3

from aws_capstone_project.config import AWS_REGION

MANUAL_S3_KEY = "docs/m1_maintenance_manual.md"

_MANUAL_CONTENT = """---
title: "M1 CNC Machining & CAM1 Inspection Operating Manual"
document_id: "M1-MAINT-REV1"
station_ids: ["M1", "CAM1"]
---

# M1 CNC Machining & CAM1 Inspection Operating Manual

## SEC-1: Station Architecture & Telemetry Timing

Machining Cell `M1` processes cast pump impellers sequentially on a fixed `2.5 s` cycle:
- **Machining Dwell (`M1`):** `2.0 s` active cutting interval `[ts_enter, ts_exit)` emitting `20` telemetry samples per channel at `10 Hz`.
- **Inter-Part Idle Gap:** `0.5 s` transfer gap emitting `5` clean idle-state samples per channel (`10 Hz`) while awaiting the next part fixture lock.
- **Vision Inspection (`CAM1`):** Downstream optical camera inspects each machined impeller immediately after `M1` exit (`~0.2 s` post-exit) and records a binary surface classification (`def_front` vs. `ok_front`) and continuous `defect_score`.

## SEC-2: Nominal Sensor Operating Bands (M1)

All three `10 Hz` channels at `M1` must remain inside their control limits during steady-state machining:
- **`spindle_temp` (deg C):** Nominal mean `65.0 C`, standard deviation `1.2 C` (expected part-mean range `61.5–68.5 C`). Sustained excursions above `70.0 C` indicate thermal overload or coolant restriction.
- **`feed_rate` (mm/min):** Nominal mean `120.0 mm/min`, standard deviation `2.5 mm/min` (expected part-mean range `112.5–127.5 mm/min`). Drift indicates servo load or axis backlash.
- **`vibration` (mm/s RMS):** Nominal mean `0.45 mm/s`, standard deviation `0.05 mm/s` (expected part-mean range `0.30–0.60 mm/s`). Structural baseline monitor; normal jitter within band is non-causal.

## SEC-3: Routine Preventive Maintenance & Counter Confounding

A scheduled routine maintenance check (spindle lubrication, fixture torque check, coolant filter inspection) is logged prior to each production run (`parts_since_maintenance = 1..1000`).
- **Confounding Warning:** Because `parts_since_maintenance` increases monotonically across every run, any mid-run raw-material change (e.g., `Batch_A` to `Batch_B` at part `501`) creates high collinearity between batch membership and maintenance counter (`r ~ 0.866`, `VIF ~ 4.0`).
- **Operational Rule:** Never treat `parts_since_maintenance` alone as a confirmed root cause without a randomized or staggered batch-order verification test (`HYPOTHESIS-NEEDS-EXPERIMENT`).

## SEC-4: Material Batch Transitions & Defect Investigation

Castings arrive in numbered material lots (`Batch_A`, `Batch_B`). Subsurface porosity or incoming alloy hardness variations between batches can elevate `def_front` rates at `CAM1` even when `spindle_temp`, `feed_rate`, and `vibration` remain strictly nominal at `M1`.
- When batch contrast is statistically significant while all `M1` sensor channels remain nominal, raise a **PROPOSED** evidence request for incoming lot metallurgy / foundry inspection rather than recalibrating `M1` machining offsets.

## SEC-5: Data Completeness, Quarantine & Escalation Policy

- **Late Telemetry (`REV-03` Option A):** Sensor readings with `ingest_ts > ts_exit` are quarantined (`LATE_SENSOR_READING`) and mark the affected part `complete = false` rather than delaying immutable lakehouse writes indefinitely.
- **Duplicate & Overlapping Events:** Duplicate records are deduplicated keeping earliest `ingest_ts` (`DUPLICATE_EVENT`); overlapping `M1` dwell windows are quarantined (`OVERLAPPING_WINDOW`) and never guessed.
- **Evidence Requests (`D-12`):** Automated investigation agents may only create `PROPOSED` evidence requests (`status = "PROPOSED"`) for human reliability engineer review.
"""


def generate_manual_markdown() -> str:
    """Return the synthetic 1-2 page M1 maintenance manual Markdown."""
    return _MANUAL_CONTENT.strip() + "\n"


def write_manual_local(output_path: str | Path) -> Path:
    """Write the synthetic maintenance manual to a local Markdown file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(generate_manual_markdown(), encoding="utf-8")
    return path


def upload_manual_to_s3(
    bucket: str,
    key: str = MANUAL_S3_KEY,
    s3_client: Any = None,
    region: str = AWS_REGION,
) -> str:
    """Upload the synthetic maintenance manual to S3 and return the s3:// URI."""
    client = s3_client or boto3.client("s3", region_name=region)
    client.put_object(
        Bucket=bucket,
        Key=key,
        Body=generate_manual_markdown().encode("utf-8"),
        ContentType="text/markdown; charset=utf-8",
    )
    return f"s3://{bucket}/{key}"


__all__ = [
    "MANUAL_S3_KEY",
    "generate_manual_markdown",
    "upload_manual_to_s3",
    "write_manual_local",
]
