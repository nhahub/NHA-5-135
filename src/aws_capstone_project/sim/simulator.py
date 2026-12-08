"""Seeded S1/S8 manufacturing simulator and clean pre-fault manifest oracle (P2, REV-01)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

import numpy as np

from aws_capstone_project.config import (
    EXPECTED_SAMPLES_PER_PART,
    M1_DWELL_SECONDS,
    M1_GAP_SECONDS,
    SENSOR_CHANNELS,
    SENSOR_HZ,
)

ScenarioType = Literal["S1", "S8"]


@dataclass(frozen=True)
class SimulatedRun:
    """Container for simulated raw events, ground-truth manifest, and DDB snapshots."""

    run_id: str
    scenario: ScenarioType
    seed: int
    sensor_readings: list[dict[str, Any]]
    part_at_station: list[dict[str, Any]]
    inspection_results: list[dict[str, Any]]
    manifest: list[dict[str, Any]]
    maintenance_events: list[dict[str, Any]]
    state_snapshots: list[dict[str, Any]]


def _sample_channel_value(rng: np.random.Generator, channel: str) -> float:
    if channel == "spindle_temp":
        return float(rng.normal(62.0, 1.2))
    if channel == "feed_rate":
        return float(rng.normal(120.0, 1.5))
    return float(rng.normal(0.18, 0.03))  # vibration nominal distractor


def generate_run(
    scenario: ScenarioType,
    seed: int,
    n_parts: int = 1000,
    run_id: str | None = None,
    inject_faults: bool = True,
    n_image_pool: int = 715,
) -> SimulatedRun:
    """Generate S1 or S8 manufacturing run with clean manifest oracle before faults."""
    rng = np.random.default_rng(seed)
    rid = run_id or f"{scenario.lower()}_seed_{seed}"
    base_ts = 1_765_200_000.0  # Fixed deterministic epoch reference

    maintenance_events = [
        {
            "run_id": rid,
            "event_type": "maintenance",
            "station_id": "M1",
            "event_ts": base_ts - 60.0,
            "ingest_ts": base_ts - 59.8,
            "description": "Routine pre-run lubrication & spindle check (non-causal)",
        }
    ]

    state_snapshots: list[dict[str, Any]] = [
        {
            "PK": f"RUN#{rid}#BATCH",
            "SK": f"{base_ts:.3f}",
            "run_id": rid,
            "effective_ts": base_ts,
            "batch_id": "Batch_A",
        }
    ]

    clean_sensors: list[dict[str, Any]] = []
    clean_parts: list[dict[str, Any]] = []
    clean_inspections: list[dict[str, Any]] = []
    manifest: list[dict[str, Any]] = []

    seq = {ch: 0 for ch in SENSOR_CHANNELS}
    stride = M1_DWELL_SECONDS + M1_GAP_SECONDS
    split_idx = n_parts // 2

    for idx in range(n_parts):
        part_num = idx + 1
        part_id = f"{rid}_P{part_num:04d}"
        ts_enter = base_ts + idx * stride
        ts_exit = ts_enter + M1_DWELL_SECONDS

        if scenario == "S1" and idx >= split_idx:
            batch_id = "Batch_B"
            p_defect = 0.18
            if idx == split_idx:
                state_snapshots.append(
                    {
                        "PK": f"RUN#{rid}#BATCH",
                        "SK": f"{ts_enter:.3f}",
                        "run_id": rid,
                        "effective_ts": ts_enter,
                        "batch_id": "Batch_B",
                    }
                )
        else:
            batch_id = "Batch_A"
            p_defect = 0.10

        is_defect = int(rng.random() < p_defect)
        img_slot = int(rng.integers(0, n_image_pool))
        image_key = f"{'def_front' if is_defect else 'ok_front'}/img_{img_slot:04d}.jpeg"
        defect_score = float(rng.uniform(0.86, 0.99) if is_defect else rng.uniform(0.01, 0.14))
        predicted_label = "def_front" if is_defect else "ok_front"

        part_window_vals: dict[str, list[float]] = {ch: [] for ch in SENSOR_CHANNELS}
        for s_idx in range(EXPECTED_SAMPLES_PER_PART):
            s_ts = round(ts_enter + s_idx * (1.0 / SENSOR_HZ), 3)
            for ch in SENSOR_CHANNELS:
                seq[ch] += 1
                val = round(_sample_channel_value(rng, ch), 6)
                part_window_vals[ch].append(val)
                clean_sensors.append(
                    {
                        "run_id": rid,
                        "event_type": "sensor_reading",
                        "station_id": "M1",
                        "channel": ch,
                        "event_ts": s_ts,
                        "ingest_ts": round(s_ts + 0.05, 3),
                        "value": val,
                        "seq": seq[ch],
                    }
                )

        clean_parts.append(
            {
                "run_id": rid,
                "event_type": "part_at_station",
                "part_id": part_id,
                "station_id": "M1",
                "ts_enter": round(ts_enter, 3),
                "ts_exit": round(ts_exit, 3),
                "event_ts": round(ts_exit, 3),
                "ingest_ts": round(ts_exit + 0.05, 3),
                "batch_id": batch_id,
            }
        )

        cam_ts = round(ts_exit + 0.25, 3)
        clean_inspections.append(
            {
                "run_id": rid,
                "event_type": "inspection_result",
                "part_id": part_id,
                "station_id": "CAM1",
                "image_key": image_key,
                "defect_score": round(defect_score, 6),
                "predicted_label": predicted_label,
                "event_ts": cam_ts,
                "ingest_ts": round(cam_ts + 0.05, 3),
                "model_version": "resnet18-p1-v1",
            }
        )

        manifest_row: dict[str, Any] = {
            "run_id": rid,
            "part_id": part_id,
            "batch_id": batch_id,
            "parts_since_maintenance": part_num,
            "ts_enter": round(ts_enter, 3),
            "ts_exit": round(ts_exit, 3),
            "image_key": image_key,
            "defect_score": round(defect_score, 6),
            "predicted_label": predicted_label,
            "defect": is_defect,
        }
        for ch in SENSOR_CHANNELS:
            arr = np.asarray(part_window_vals[ch], dtype=float)
            manifest_row[f"{ch}_mean"] = float(np.mean(arr))
            manifest_row[f"{ch}_max"] = float(np.max(arr))
            manifest_row[f"{ch}_std"] = float(np.std(arr, ddof=1))
            manifest_row[f"{ch}_count"] = int(arr.size)
            manifest_row[f"{ch}_expected_count"] = EXPECTED_SAMPLES_PER_PART
        manifest.append(manifest_row)

    if not inject_faults:
        return SimulatedRun(
            run_id=rid,
            scenario=scenario,
            seed=seed,
            sensor_readings=clean_sensors,
            part_at_station=clean_parts,
            inspection_results=clean_inspections,
            manifest=manifest,
            maintenance_events=maintenance_events,
            state_snapshots=state_snapshots,
        )

    # Post-manifest fault injection: ~0.5% dropped, ~1% late, ~1% duplicates
    faulted_sensors: list[dict[str, Any]] = []
    for ev in clean_sensors:
        r = rng.random()
        if r < 0.005:
            continue  # missing reading
        ev_copy = dict(ev)
        if 0.005 <= r < 0.015:
            ev_copy["ingest_ts"] = round(ev_copy["event_ts"] + 15.0, 3)  # late arrival
        faulted_sensors.append(ev_copy)
        if rng.random() < 0.01:
            dup = dict(ev_copy)
            dup["ingest_ts"] = round(ev_copy["ingest_ts"] + 0.2, 3)
            faulted_sensors.append(dup)

    return SimulatedRun(
        run_id=rid,
        scenario=scenario,
        seed=seed,
        sensor_readings=faulted_sensors,
        part_at_station=clean_parts,
        inspection_results=clean_inspections,
        manifest=manifest,
        maintenance_events=maintenance_events,
        state_snapshots=state_snapshots,
    )
