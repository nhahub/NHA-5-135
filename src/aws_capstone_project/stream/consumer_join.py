"""Python/Pandas stream deduplication, M1 window join, and REV-03 Option A Parquet writer."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from aws_capstone_project.config import (
    EXPECTED_SAMPLES_PER_PART,
    MAX_LATE_BUFFER_SECONDS,
    SENSOR_CHANNELS,
)
from aws_capstone_project.sim.simulator import SimulatedRun


def _dedupe_earliest(df: pd.DataFrame, key_cols: list[str]) -> pd.DataFrame:
    if df.empty:
        return df
    return (
        df.sort_values("ingest_ts", ascending=True, kind="mergesort")
        .drop_duplicates(subset=key_cols, keep="first")
        .reset_index(drop=True)
    )


def join_and_aggregate(
    run: SimulatedRun,
    max_late_buffer_s: float = MAX_LATE_BUFFER_SECONDS,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Dedupe REV-01 streams, join M1 [ts_enter, ts_exit), and apply REV-03 Option A."""
    sensors_df = _dedupe_earliest(
        pd.DataFrame(run.sensor_readings),
        ["run_id", "station_id", "channel", "seq"],
    )
    parts_df = _dedupe_earliest(
        pd.DataFrame(run.part_at_station),
        ["run_id", "part_id", "station_id"],
    )
    insp_df = _dedupe_earliest(
        pd.DataFrame(run.inspection_results),
        ["run_id", "part_id"],
    )

    # Restrict strictly to M1 sensor readings
    if not sensors_df.empty:
        sensors_df = sensors_df[sensors_df["station_id"] == "M1"].copy()
    parts_df = parts_df[parts_df["station_id"] == "M1"].sort_values("ts_enter").reset_index(drop=True)

    # Flag overlapping M1 part intervals rather than guessing
    overlaps: set[str] = set()
    prev_exit = -float("inf")
    prev_pid = ""
    for row in parts_df.itertuples(index=False):
        if row.ts_enter < prev_exit:
            overlaps.add(prev_pid)
            overlaps.add(row.part_id)
        if row.ts_exit > prev_exit:
            prev_exit = float(row.ts_exit)
            prev_pid = str(row.part_id)

    insp_map = {
        r["part_id"]: r for r in insp_df.to_dict(orient="records")
    }

    # Index M1 sensor readings by event_ts for clean interval lookup
    late_records: list[dict[str, Any]] = []
    lake_rows: list[dict[str, Any]] = []

    if not sensors_df.empty:
        ev_ts_arr = sensors_df["event_ts"].to_numpy()
        in_ts_arr = sensors_df["ingest_ts"].to_numpy()
        ch_arr = sensors_df["channel"].to_numpy()
        val_arr = sensors_df["value"].to_numpy()
        seq_arr = sensors_df["seq"].to_numpy()
    else:
        ev_ts_arr = in_ts_arr = ch_arr = val_arr = seq_arr = np.array([])

    for idx, p_row in enumerate(parts_df.itertuples(index=False), start=1):
        pid = str(p_row.part_id)
        te = float(p_row.ts_enter)
        tx = float(p_row.ts_exit)
        emit_horizon = tx + max_late_buffer_s
        has_overlap = pid in overlaps

        mask = (ev_ts_arr >= te) & (ev_ts_arr < tx) if ev_ts_arr.size else np.array([], dtype=bool)
        insp = insp_map.get(pid, {})

        row_out: dict[str, Any] = {
            "run_id": run.run_id,
            "part_id": pid,
            "batch_id": str(p_row.batch_id),
            "parts_since_maintenance": idx,
            "ts_enter": te,
            "ts_exit": tx,
            "event_ts": tx,
            "ingest_ts": float(p_row.ingest_ts),
            "emit_ts": emit_horizon,
            "image_key": insp.get("image_key"),
            "defect_score": insp.get("defect_score"),
            "predicted_label": insp.get("predicted_label"),
            "defect": 1 if insp.get("predicted_label") == "def_front" else 0,
            "overlap_flag": has_overlap,
            "partial_window": False,
            "complete": True,
        }

        per_ch: dict[str, list[float]] = {ch: [] for ch in SENSOR_CHANNELS}
        if ev_ts_arr.size:
            for e_t, i_t, ch, val, sq in zip(
                ev_ts_arr[mask], in_ts_arr[mask], ch_arr[mask], val_arr[mask], seq_arr[mask]
            ):
                # REV-03 Option A: reading arriving after emit_horizon or flagged late > tx
                if float(i_t) > tx + 1.0:
                    row_out["complete"] = False
                    late_records.append(
                        {
                            "run_id": run.run_id,
                            "part_id": pid,
                            "station_id": "M1",
                            "channel": str(ch),
                            "seq": int(sq),
                            "event_ts": float(e_t),
                            "ingest_ts": float(i_t),
                            "value": float(val),
                            "reason": "late_arrival_rev03_opt_a",
                        }
                    )
                    if float(i_t) > emit_horizon:
                        continue
                per_ch[str(ch)].append(float(val))

        for ch in SENSOR_CHANNELS:
            vals = per_ch[ch]
            cnt = len(vals)
            row_out[f"{ch}_count"] = cnt
            row_out[f"{ch}_expected_count"] = EXPECTED_SAMPLES_PER_PART
            if cnt == 0:
                row_out[f"{ch}_mean"] = None
                row_out[f"{ch}_max"] = None
                row_out[f"{ch}_std"] = None
                row_out["partial_window"] = True
            else:
                arr = np.asarray(vals, dtype=float)
                row_out[f"{ch}_mean"] = float(np.mean(arr))
                row_out[f"{ch}_max"] = float(np.max(arr))
                row_out[f"{ch}_std"] = float(np.std(arr, ddof=1)) if cnt > 1 else None
                if cnt < EXPECTED_SAMPLES_PER_PART:
                    row_out["partial_window"] = True

        lake_rows.append(row_out)

    return pd.DataFrame(lake_rows), pd.DataFrame(late_records)


def write_parquet_outputs(
    lake_df: pd.DataFrame,
    quarantine_df: pd.DataFrame,
    out_root: Path,
    run_id: str,
) -> tuple[Path, Path]:
    """Write 1 compacted Snappy Parquet file per run_id into lake/ and quarantine/."""
    lake_path = out_root / "lake" / f"run_id={run_id}" / "part_telemetry.parquet"
    quar_path = out_root / "quarantine" / f"run_id={run_id}" / "late_events.parquet"
    lake_path.parent.mkdir(parents=True, exist_ok=True)
    quar_path.parent.mkdir(parents=True, exist_ok=True)

    lake_df.to_parquet(lake_path, compression="snappy", index=False)
    quarantine_df.to_parquet(quar_path, compression="snappy", index=False)
    return lake_path, quar_path
