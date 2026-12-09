"""P2 manufacturing line simulator (S1/S8, 10 Hz M1 sensors, CAM1 inspection, faults & DDB snapshots)."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import numpy as np

from aws_capstone_project.config import (
    CHANNELS,
    FAULT_RATES,
    IDLE_GAP_SEC,
    M1_DWELL_SEC,
    PARTS_PER_RUN,
    SAMPLE_HZ,
    SCENARIO_DEFECT_PROBS,
    SIM_NOMINAL_PARAMS,
    format_utc_iso,
)
from aws_capstone_project.sim.oracle import ChannelOracleStats, PartOracleRecord
from aws_capstone_project.sim.prediction_cache import PredictionCache

DEFAULT_BASE_TS = datetime(2026, 12, 8, 12, 0, 0, tzinfo=timezone.utc).timestamp()


@dataclass
class SimulationResult:
    """Complete output of a single simulated manufacturing run."""

    run_id: str
    scenario: str
    seed: int
    inject_faults: bool
    maintenance_ts: float
    maintenance_event: dict[str, Any]
    oracle_manifest: list[PartOracleRecord]
    events: list[dict[str, Any]]
    snapshots: list[dict[str, Any]]
    fault_summary: dict[str, int]

    def build_event_stream(self) -> list[dict[str, Any]]:
        """Return events sorted chronologically by (ingest_ts, event_ts)."""
        return build_event_stream(self.events)


def build_event_stream(events: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Sort emitted events chronologically by (ingest_ts, event_ts) for Kinesis arrival order."""
    copied = [dict(e) for e in events]
    copied.sort(key=lambda e: (float(e["ingest_ts"]), float(e["event_ts"]), str(e.get("event_type", ""))))
    return copied


def _compute_channel_stats(values: list[float], expected_count: int) -> ChannelOracleStats:
    count = len(values)
    if count == 0:
        return ChannelOracleStats(mean=None, max=None, std=None, count=0, expected_count=expected_count)
    arr = np.asarray(values, dtype=np.float64)
    mean_val = float(np.mean(arr))
    max_val = float(np.max(arr))
    std_val = float(np.std(arr, ddof=1)) if count >= 2 else None
    return ChannelOracleStats(
        mean=mean_val,
        max=max_val,
        std=std_val,
        count=count,
        expected_count=expected_count,
    )


def simulate_run(
    scenario: str,
    seed: int,
    run_id: str | None = None,
    prediction_cache: PredictionCache | None = None,
    inject_faults: bool = True,
    num_parts: int = PARTS_PER_RUN,
    base_ts: float = DEFAULT_BASE_TS,
    fault_rates: Mapping[str, float] | None = None,
) -> SimulationResult:
    """Simulate a 10 Hz M1 + CAM1 run, recording pre-fault oracle before fault injection."""
    if scenario not in SCENARIO_DEFECT_PROBS:
        raise ValueError(f"Unsupported scenario {scenario!r}; expected one of {list(SCENARIO_DEFECT_PROBS)}")
    if num_parts <= 0:
        raise ValueError("num_parts must be positive")

    resolved_run_id = run_id or f"{scenario.lower()}_seed{seed}"
    cache = prediction_cache or PredictionCache.from_synthetic_715(seed=42)
    rng = np.random.default_rng(seed)
    rates = dict(FAULT_RATES)
    if fault_rates:
        rates.update(fault_rates)

    idle_ticks = int(round(IDLE_GAP_SEC * SAMPLE_HZ))
    dwell_ticks = int(round(M1_DWELL_SEC * SAMPLE_HZ))
    cycle_ticks = idle_ticks + dwell_ticks

    maintenance_ts = round(float(base_ts) - 60.0, 6)
    maintenance_event: dict[str, Any] = {
        "event_type": "routine_maintenance",
        "station_id": "M1",
        "maintenance_ts": maintenance_ts,
        "description": "Pre-run scheduled spindle calibration and fixture inspection",
    }

    clean_events: list[dict[str, Any]] = []
    # Track which clean_events index belongs to an in-window sensor reading and its part ts_exit
    in_window_sensor_indices: dict[int, float] = {}
    oracle_manifest: list[PartOracleRecord] = []
    snapshots: list[dict[str, Any]] = []

    batch_probs = SCENARIO_DEFECT_PROBS[scenario]

    for idx in range(num_parts):
        part_num = idx + 1
        part_id = f"P{part_num:04d}"
        if scenario == "S1":
            batch_id = "Batch_A" if part_num <= (num_parts // 2) else "Batch_B"
        else:
            batch_id = "Batch_A"

        cycle_start_tick = idx * cycle_ticks
        enter_tick = cycle_start_tick + idle_ticks
        exit_tick = enter_tick + dwell_ticks

        ts_enter = round(base_ts + enter_tick / SAMPLE_HZ, 6)
        ts_exit = round(base_ts + exit_tick / SAMPLE_HZ, 6)

        if idx == 0:
            snapshots.append(
                {
                    "run_id": resolved_run_id,
                    "effective_ts": round(base_ts, 6),
                    "sk": f"SNAP#{format_utc_iso(base_ts)}",
                    "active_batch": "Batch_A",
                    "parts_since_maintenance": 0,
                    "maintenance_event": maintenance_event,
                }
            )
        elif scenario == "S1" and part_num == (num_parts // 2) + 1:
            snapshots.append(
                {
                    "run_id": resolved_run_id,
                    "effective_ts": ts_enter,
                    "sk": f"SNAP#{format_utc_iso(ts_enter)}",
                    "active_batch": "Batch_B",
                    "parts_since_maintenance": part_num - 1,
                    "maintenance_event": None,
                }
            )

        # 1. Idle-gap sensor readings (5 readings/channel/gap before part enters M1)
        for tick in range(cycle_start_tick, enter_tick):
            event_ts = round(base_ts + tick / SAMPLE_HZ, 6)
            for ch in CHANNELS:
                mean_p, std_p = SIM_NOMINAL_PARAMS[ch]
                val = float(rng.normal(mean_p, std_p))
                ingest_ts = round(event_ts + float(rng.uniform(0.01, 0.08)), 6)
                clean_events.append(
                    {
                        "run_id": resolved_run_id,
                        "event_type": "sensor_reading",
                        "station_id": "M1",
                        "channel": ch,
                        "event_ts": event_ts,
                        "ingest_ts": ingest_ts,
                        "value": val,
                        "seq": tick + 1,
                    }
                )

        # 2. In-window M1 sensor readings [ts_enter, ts_exit) -> 20 readings/channel
        part_channel_vals: dict[str, list[float]] = {ch: [] for ch in CHANNELS}
        for tick in range(enter_tick, exit_tick):
            event_ts = round(base_ts + tick / SAMPLE_HZ, 6)
            for ch in CHANNELS:
                mean_p, std_p = SIM_NOMINAL_PARAMS[ch]
                val = float(rng.normal(mean_p, std_p))
                part_channel_vals[ch].append(val)
                # Keep clean ingest_ts <= ts_exit even on the last sample (ts_exit - 0.1)
                ingest_ts = round(event_ts + float(rng.uniform(0.01, 0.08)), 6)
                in_window_sensor_indices[len(clean_events)] = ts_exit
                clean_events.append(
                    {
                        "run_id": resolved_run_id,
                        "event_type": "sensor_reading",
                        "station_id": "M1",
                        "channel": ch,
                        "event_ts": event_ts,
                        "ingest_ts": ingest_ts,
                        "value": val,
                        "seq": tick + 1,
                    }
                )

        # 3. PartAtStation event emitted at ts_exit
        clean_events.append(
            {
                "run_id": resolved_run_id,
                "event_type": "part_at_station",
                "part_id": part_id,
                "station_id": "M1",
                "ts_enter": ts_enter,
                "ts_exit": ts_exit,
                "event_ts": ts_exit,
                "ingest_ts": round(ts_exit + 0.1, 6),
                "batch_id": batch_id,
            }
        )

        # 4. CAM1 InspectionResult event emitted inside the post-exit transfer window
        p_defect = float(batch_probs[batch_id])
        is_defect = bool(rng.random() < p_defect)
        sampled_pred = cache.sample_for_part(is_defect=is_defect, rng=rng)
        insp_event_ts = round(ts_exit + 0.2, 6)
        insp_ingest_ts = round(ts_exit + 0.3, 6)
        clean_events.append(
            {
                "run_id": resolved_run_id,
                "event_type": "inspection_result",
                "part_id": part_id,
                "station_id": "CAM1",
                "image_key": sampled_pred.image_key,
                "defect_score": sampled_pred.defect_score,
                "predicted_label": sampled_pred.predicted_label,
                "event_ts": insp_event_ts,
                "ingest_ts": insp_ingest_ts,
                "model_version": sampled_pred.model_version,
            }
        )

        # 5. Record pre-fault Simulator Ground-Truth Manifest BEFORE fault injection
        oracle_manifest.append(
            PartOracleRecord(
                run_id=resolved_run_id,
                part_id=part_id,
                batch_id=batch_id,
                ts_enter=ts_enter,
                ts_exit=ts_exit,
                parts_since_maintenance=part_num,
                is_defect=is_defect,
                image_key=sampled_pred.image_key,
                defect_score=sampled_pred.defect_score,
                predicted_label=sampled_pred.predicted_label,
                model_version=sampled_pred.model_version,
                channel_stats={
                    ch: _compute_channel_stats(part_channel_vals[ch], expected_count=dwell_ticks)
                    for ch in CHANNELS
                },
            )
        )

    fault_summary = {
        "dropped_missing": 0,
        "late_buffered": 0,
        "late_post_watermark": 0,
        "duplicates": 0,
    }

    if not inject_faults:
        stream_events = build_event_stream(clean_events)
        return SimulationResult(
            run_id=resolved_run_id,
            scenario=scenario,
            seed=seed,
            inject_faults=False,
            maintenance_ts=maintenance_ts,
            maintenance_event=maintenance_event,
            oracle_manifest=oracle_manifest,
            events=stream_events,
            snapshots=snapshots,
            fault_summary=fault_summary,
        )

    # Fault injection (post-manifest):
    # - ~0.5% missing in-window sensor readings (dropped)
    # - ~1% late in-window sensor readings (~50% at ts_exit + 4.0s, ~50% at ts_exit + 12.0s)
    # - ~1% duplicate events across surviving events (clone with ingest_ts += 2.5s)
    faulty_events: list[dict[str, Any]] = []
    p_missing = float(rates.get("missing", 0.005))
    p_late = float(rates.get("late", 0.01))
    p_dupe = float(rates.get("dupe", 0.01))

    for ev_idx, ev in enumerate(clean_events):
        if ev_idx in in_window_sensor_indices:
            part_ts_exit = in_window_sensor_indices[ev_idx]
            u = float(rng.random())
            if u < p_missing:
                fault_summary["dropped_missing"] += 1
                continue
            ev_copy = dict(ev)
            if u < p_missing + p_late:
                if float(rng.random()) < 0.5:
                    ev_copy["ingest_ts"] = round(part_ts_exit + 4.0, 6)
                    fault_summary["late_buffered"] += 1
                else:
                    ev_copy["ingest_ts"] = round(part_ts_exit + 12.0, 6)
                    fault_summary["late_post_watermark"] += 1
            faulty_events.append(ev_copy)
        else:
            faulty_events.append(dict(ev))

    duplicates: list[dict[str, Any]] = []
    for ev in faulty_events:
        if float(rng.random()) < p_dupe:
            dup = dict(ev)
            dup["ingest_ts"] = round(float(ev["ingest_ts"]) + 2.5, 6)
            duplicates.append(dup)
            fault_summary["duplicates"] += 1

    faulty_events.extend(duplicates)
    stream_events = build_event_stream(faulty_events)

    return SimulationResult(
        run_id=resolved_run_id,
        scenario=scenario,
        seed=seed,
        inject_faults=True,
        maintenance_ts=maintenance_ts,
        maintenance_event=maintenance_event,
        oracle_manifest=oracle_manifest,
        events=stream_events,
        snapshots=snapshots,
        fault_summary=fault_summary,
    )


__all__ = [
    "DEFAULT_BASE_TS",
    "SimulationResult",
    "build_event_stream",
    "simulate_run",
]
