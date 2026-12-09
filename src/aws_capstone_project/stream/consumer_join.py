"""P4 Python consumer & pandas join implementing REV-01, REV-03 Option A, and Snappy Parquet output."""

from __future__ import annotations

import bisect
import json
import math
import time
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import boto3
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from aws_capstone_project.config import (
    AWS_REGION,
    CHANNELS,
    LATE_WATERMARK_SEC,
    SAMPLE_HZ,
)
from aws_capstone_project.lakehouse.athena_lakehouse import (
    LAKE_PARTS_COLUMNS,
    QUARANTINE_EVENTS_COLUMNS,
    arrow_schema_from_columns,
)
from aws_capstone_project.sim.schemas import (
    InspectionResult,
    PartAtStation,
    SensorReading,
    parse_event,
)

IDLE_DISCARD_MAX_DELAY_SEC = 2.0

PART_SUMMARY_ARROW_SCHEMA = arrow_schema_from_columns(LAKE_PARTS_COLUMNS)
QUARANTINE_ARROW_SCHEMA = arrow_schema_from_columns(QUARANTINE_EVENTS_COLUMNS)


@dataclass
class _PartWindowState:
    part_event: PartAtStation
    channel_values: dict[str, list[float]] = field(
        default_factory=lambda: {ch: [] for ch in CHANNELS}
    )
    inspection: InspectionResult | None = None
    overlap_flag: bool = False
    late_reading_count: int = 0
    watermark_closed: bool = False


@dataclass
class JoinResult:
    """Outputs and diagnostics produced by the P4 stream consumer and join."""

    run_id: str
    part_summary_df: pd.DataFrame
    quarantine_df: pd.DataFrame
    part_summary_path: Path | None = None
    quarantine_path: Path | None = None
    part_summary_s3_uri: str | None = None
    quarantine_s3_uri: str | None = None
    benign_idle_discarded: int = 0
    duplicate_events: int = 0
    late_sensor_readings: int = 0
    overlapping_windows: int = 0
    invalid_or_unmatched: int = 0
    max_watermark_ts: float | None = None
    watermark_closed_parts: int = 0


def _make_quarantine_row(raw: Mapping[str, Any], reason_code: str) -> dict[str, Any]:
    event_ts_raw = raw.get("event_ts")
    ingest_ts_raw = raw.get("ingest_ts")
    seq_raw = raw.get("seq")
    return {
        "event_type": str(raw.get("event_type") or "unknown"),
        "reason_code": reason_code,
        "part_id": str(raw["part_id"]) if raw.get("part_id") is not None else None,
        "station_id": str(raw.get("station_id") or "UNKNOWN"),
        "channel": str(raw["channel"]) if raw.get("channel") is not None else None,
        "seq": int(seq_raw) if isinstance(seq_raw, (int, np.integer)) and not isinstance(seq_raw, bool) else None,
        "event_ts": float(event_ts_raw) if isinstance(event_ts_raw, (int, float, np.number)) and math.isfinite(float(event_ts_raw)) else None,
        "ingest_ts": float(ingest_ts_raw) if isinstance(ingest_ts_raw, (int, float, np.number)) and math.isfinite(float(ingest_ts_raw)) else None,
        "payload_json": json.dumps(dict(raw), sort_keys=True, default=str),
    }


def _model_to_raw(ev: SensorReading | PartAtStation | InspectionResult) -> dict[str, Any]:
    return ev.model_dump()


def consume_and_join_events(
    events: Iterable[Mapping[str, Any]],
    run_id: str,
    output_dir: str | Path | None = None,
    s3_bucket: str | None = None,
    s3_client: Any = None,
    max_late_buffer: float = LATE_WATERMARK_SEC,
    region: str = AWS_REGION,
) -> JoinResult:
    """Deduplicate, watermark-buffer, join M1 + CAM1 events, and emit Snappy Parquet."""
    quarantine_rows: list[dict[str, Any]] = []
    duplicate_events = 0
    invalid_or_unmatched = 0
    benign_idle_discarded = 0
    late_sensor_readings = 0
    overlapping_windows = 0

    # Step 1: Validate & deduplicate keeping earliest ingest_ts per REV-01 key
    canonical_entries: dict[tuple[Any, ...], tuple[int, SensorReading | PartAtStation | InspectionResult]] = {}
    arrival_seq = 0
    for item in events:
        raw = dict(item)
        if raw.get("event_type") == "run_end":
            continue
        if "run_id" in raw and raw["run_id"] not in (None, "", run_id):
            continue

        try:
            parsed = parse_event(raw)
        except (ValueError, TypeError, KeyError):
            quarantine_rows.append(_make_quarantine_row(raw, "INVALID_OR_UNMATCHED"))
            invalid_or_unmatched += 1
            continue

        dkey = parsed.dedupe_key()
        if dkey not in canonical_entries:
            canonical_entries[dkey] = (arrival_seq, parsed)
            arrival_seq += 1
        else:
            prev_seq, prev_ev = canonical_entries[dkey]
            duplicate_events += 1
            if parsed.ingest_ts < prev_ev.ingest_ts:
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(prev_ev), "DUPLICATE_EVENT"))
                canonical_entries[dkey] = (prev_seq, parsed)
            else:
                quarantine_rows.append(_make_quarantine_row(raw, "DUPLICATE_EVENT"))

    # Preserve arrival order across canonical events
    ordered_events = [
        ev for _, ev in sorted(canonical_entries.values(), key=lambda pair: pair[0])
    ]

    # Step 2: Simulate event-time watermark W = max(event_ts) and check M1 window overlaps
    watermark: float | None = None
    pending_windows: list[_PartWindowState] = []
    accepted_windows: list[_PartWindowState] = []
    window_by_part: dict[str, _PartWindowState] = {}
    overlap_intervals: list[tuple[float, float]] = []

    sensor_events: list[SensorReading] = []
    inspection_events: list[InspectionResult] = []

    for ev in ordered_events:
        if watermark is None or ev.event_ts > watermark:
            watermark = ev.event_ts

        # Mark buffered windows closed once W >= ts_exit + max_late_buffer (REV-03 Option A)
        if pending_windows:
            still_pending: list[_PartWindowState] = []
            for win in pending_windows:
                if watermark >= win.part_event.ts_exit + max_late_buffer:
                    win.watermark_closed = True
                else:
                    still_pending.append(win)
            pending_windows = still_pending

        if isinstance(ev, PartAtStation):
            if ev.station_id != "M1":
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(ev), "INVALID_OR_UNMATCHED"))
                invalid_or_unmatched += 1
                continue

            # Check overlap against existing accepted M1 windows
            overlapped_existing: list[_PartWindowState] = [
                w
                for w in accepted_windows
                if w.part_event.ts_enter < ev.ts_exit and ev.ts_enter < w.part_event.ts_exit
            ]
            if overlapped_existing:
                for w in overlapped_existing:
                    w.overlap_flag = True
                    ov_start = max(w.part_event.ts_enter, ev.ts_enter)
                    ov_end = min(w.part_event.ts_exit, ev.ts_exit)
                    if ov_start < ov_end:
                        overlap_intervals.append((ov_start, ov_end))
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(ev), "OVERLAPPING_WINDOW"))
                overlapping_windows += 1
                continue

            state = _PartWindowState(part_event=ev)
            accepted_windows.append(state)
            pending_windows.append(state)
            window_by_part[ev.part_id] = state

        elif isinstance(ev, SensorReading):
            if ev.station_id != "M1":
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(ev), "INVALID_OR_UNMATCHED"))
                invalid_or_unmatched += 1
                continue
            sensor_events.append(ev)

        elif isinstance(ev, InspectionResult):
            if ev.station_id != "CAM1":
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(ev), "INVALID_OR_UNMATCHED"))
                invalid_or_unmatched += 1
                continue
            inspection_events.append(ev)

    # Sort accepted M1 windows by ts_enter for fast bisect attribution
    accepted_windows.sort(key=lambda w: (w.part_event.ts_enter, w.part_event.part_id))
    win_starts = [w.part_event.ts_enter for w in accepted_windows]

    # Step 3: Attribute M1 sensor readings, discard clean 0.5s idle gaps, quarantine late/unmatched
    for sev in sensor_events:
        # First verify reading does not fall inside an ambiguous overlapping interval
        if any(start <= sev.event_ts < end for start, end in overlap_intervals):
            quarantine_rows.append(_make_quarantine_row(_model_to_raw(sev), "OVERLAPPING_WINDOW"))
            continue

        matched_win: _PartWindowState | None = None
        if accepted_windows:
            pos = bisect.bisect_right(win_starts, sev.event_ts) - 1
            if pos >= 0:
                candidate = accepted_windows[pos]
                if candidate.part_event.ts_enter <= sev.event_ts < candidate.part_event.ts_exit:
                    matched_win = candidate

        if matched_win is not None:
            if sev.ingest_ts > matched_win.part_event.ts_exit:
                # REV-03 Option A: quarantine late reading and mark part incomplete
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(sev), "LATE_SENSOR_READING"))
                matched_win.late_reading_count += 1
                late_sensor_readings += 1
            else:
                matched_win.channel_values[sev.channel].append(float(sev.value))
        else:
            if sev.ingest_ts <= sev.event_ts + IDLE_DISCARD_MAX_DELAY_SEC:
                # Benignly discard clean 0.5 s inter-part idle-gap readings
                benign_idle_discarded += 1
            else:
                quarantine_rows.append(_make_quarantine_row(_model_to_raw(sev), "INVALID_OR_UNMATCHED"))
                invalid_or_unmatched += 1

    # Step 4: Join CAM1 InspectionResult on part_id
    for iev in inspection_events:
        win = window_by_part.get(iev.part_id)
        if win is None:
            quarantine_rows.append(_make_quarantine_row(_model_to_raw(iev), "INVALID_OR_UNMATCHED"))
            invalid_or_unmatched += 1
        else:
            win.inspection = iev

    # Step 5: Build exact Parquet-compatible DataFrames (NO run_id column!)
    part_rows: list[dict[str, Any]] = []
    for idx, win in enumerate(accepted_windows, start=1):
        pe = win.part_event
        insp = win.inspection
        expected_cnt = int(round((pe.ts_exit - pe.ts_enter) * SAMPLE_HZ))

        row: dict[str, Any] = {
            "part_id": pe.part_id,
            "batch_id": pe.batch_id,
            "ts_enter": float(pe.ts_enter),
            "ts_exit": float(pe.ts_exit),
            "m1_ingest_ts": float(pe.ingest_ts),
            "image_key": insp.image_key if insp is not None else None,
            "defect_score": float(insp.defect_score) if insp is not None else None,
            "predicted_label": insp.predicted_label if insp is not None else None,
            "model_version": insp.model_version if insp is not None else None,
            "inspection_ts": float(insp.event_ts) if insp is not None else None,
            "inspection_ingest_ts": float(insp.ingest_ts) if insp is not None else None,
            "parts_since_maintenance": idx,
            "overlap_flag": bool(win.overlap_flag),
            "late_reading_count": int(win.late_reading_count),
        }

        total_count = 0
        total_expected = 0
        any_partial_channel = False
        for ch in CHANNELS:
            vals = win.channel_values[ch]
            cnt = len(vals)
            total_count += cnt
            total_expected += expected_cnt
            if 0 < cnt < expected_cnt:
                any_partial_channel = True

            if cnt == 0:
                row[f"{ch}_mean"] = None
                row[f"{ch}_max"] = None
                row[f"{ch}_std"] = None
            else:
                arr = np.asarray(vals, dtype=np.float64)
                row[f"{ch}_mean"] = float(np.mean(arr))
                row[f"{ch}_max"] = float(np.max(arr))
                row[f"{ch}_std"] = float(np.std(arr, ddof=1)) if cnt >= 2 else None
            row[f"{ch}_count"] = int(cnt)
            row[f"{ch}_expected_count"] = int(expected_cnt)

        partial_window = any_partial_channel or (0 < total_count < total_expected)
        complete = (
            win.late_reading_count == 0
            and (not win.overlap_flag)
            and (insp is not None)
        )
        row["partial_window"] = bool(partial_window)
        row["complete"] = bool(complete)
        part_rows.append(row)

    part_table = pa.Table.from_pylist(part_rows, schema=PART_SUMMARY_ARROW_SCHEMA)
    quarantine_table = pa.Table.from_pylist(quarantine_rows, schema=QUARANTINE_ARROW_SCHEMA)

    part_summary_df = part_table.to_pandas()
    quarantine_df = quarantine_table.to_pandas()

    part_summary_path: Path | None = None
    quarantine_path: Path | None = None
    part_summary_s3_uri: str | None = None
    quarantine_s3_uri: str | None = None

    if output_dir is not None:
        base_out = Path(output_dir)
        lake_dir = base_out / "lake" / f"run_id={run_id}"
        quar_dir = base_out / "quarantine" / f"run_id={run_id}"
        lake_dir.mkdir(parents=True, exist_ok=True)
        quar_dir.mkdir(parents=True, exist_ok=True)
        part_summary_path = lake_dir / "part_summary.parquet"
        quarantine_path = quar_dir / "quarantine.parquet"
        pq.write_table(part_table, part_summary_path, compression="snappy")
        pq.write_table(quarantine_table, quarantine_path, compression="snappy")

    if s3_bucket is not None:
        client = s3_client or boto3.client("s3", region_name=region)
        lake_key = f"lake/run_id={run_id}/part_summary.parquet"
        quar_key = f"quarantine/run_id={run_id}/quarantine.parquet"

        part_buf = pa.BufferOutputStream()
        pq.write_table(part_table, part_buf, compression="snappy")
        client.put_object(Bucket=s3_bucket, Key=lake_key, Body=part_buf.getvalue().to_pybytes())
        part_summary_s3_uri = f"s3://{s3_bucket}/{lake_key}"

        quar_buf = pa.BufferOutputStream()
        pq.write_table(quarantine_table, quar_buf, compression="snappy")
        client.put_object(Bucket=s3_bucket, Key=quar_key, Body=quar_buf.getvalue().to_pybytes())
        quarantine_s3_uri = f"s3://{s3_bucket}/{quar_key}"

    return JoinResult(
        run_id=run_id,
        part_summary_df=part_summary_df,
        quarantine_df=quarantine_df,
        part_summary_path=part_summary_path,
        quarantine_path=quarantine_path,
        part_summary_s3_uri=part_summary_s3_uri,
        quarantine_s3_uri=quarantine_s3_uri,
        benign_idle_discarded=benign_idle_discarded,
        duplicate_events=duplicate_events,
        late_sensor_readings=late_sensor_readings,
        overlapping_windows=overlapping_windows,
        invalid_or_unmatched=invalid_or_unmatched,
        max_watermark_ts=watermark,
        watermark_closed_parts=sum(1 for w in accepted_windows if w.watermark_closed),
    )


def consume_jsonl_and_join(
    jsonl_path: str | Path,
    run_id: str,
    output_dir: str | Path | None = None,
    s3_bucket: str | None = None,
    s3_client: Any = None,
    max_late_buffer: float = LATE_WATERMARK_SEC,
    region: str = AWS_REGION,
) -> JoinResult:
    """Read events from a local JSONL file and run the P4 join."""
    lines = Path(jsonl_path).read_text(encoding="utf-8").splitlines()
    events = [json.loads(line) for line in lines if line.strip()]
    return consume_and_join_events(
        events=events,
        run_id=run_id,
        output_dir=output_dir,
        s3_bucket=s3_bucket,
        s3_client=s3_client,
        max_late_buffer=max_late_buffer,
        region=region,
    )


def consume_kinesis_and_join(
    stream_name: str,
    run_id: str,
    kinesis_client: Any = None,
    region: str = AWS_REGION,
    max_records: int | None = None,
    idle_timeout_sec: float = 5.0,
    poll_interval_sec: float = 0.1,
    output_dir: str | Path | None = None,
    s3_bucket: str | None = None,
    s3_client: Any = None,
    max_late_buffer: float = LATE_WATERMARK_SEC,
) -> JoinResult:
    """Consume bounded Kinesis stream records for run_id and execute P4 join."""
    client = kinesis_client or boto3.client("kinesis", region_name=region)

    shards: list[dict[str, Any]] = []
    next_token: str | None = None
    while True:
        kwargs: dict[str, Any] = {"StreamName": stream_name}
        if next_token is not None:
            kwargs["NextToken"] = next_token
        resp = client.list_shards(**kwargs)
        shards.extend(resp.get("Shards", []))
        next_token = resp.get("NextToken")
        if not next_token:
            break

    shard_iterators: dict[str, str | None] = {}
    for shard in shards:
        sid = shard["ShardId"]
        it_resp = client.get_shard_iterator(
            StreamName=stream_name,
            ShardId=sid,
            ShardIteratorType="TRIM_HORIZON",
        )
        shard_iterators[sid] = it_resp.get("ShardIterator")

    collected: list[dict[str, Any]] = []
    seen_for_run = False
    last_run_event_wall = time.monotonic()
    start_wall = last_run_event_wall
    run_end_seen = False

    while shard_iterators and not run_end_seen:
        active_iters = {sid: it for sid, it in shard_iterators.items() if it is not None}
        if not active_iters:
            break

        all_caught_up = True
        got_record_for_run_this_round = False

        for sid, iterator in list(active_iters.items()):
            resp = client.get_records(ShardIterator=iterator, Limit=1000)
            shard_iterators[sid] = resp.get("NextShardIterator")
            millis_behind = int(resp.get("MillisBehindLatest", 0))
            if millis_behind > 0:
                all_caught_up = False

            for rec in resp.get("Records", []):
                payload = json.loads(rec["Data"].decode("utf-8"))
                if payload.get("run_id") != run_id:
                    continue
                if payload.get("event_type") == "run_end":
                    run_end_seen = True
                    break
                collected.append(payload)
                seen_for_run = True
                got_record_for_run_this_round = True
                last_run_event_wall = time.monotonic()
                if max_records is not None and len(collected) >= max_records:
                    run_end_seen = True
                    break

            if run_end_seen:
                break

        if run_end_seen:
            break

        now = time.monotonic()
        if all_caught_up:
            if seen_for_run and (now - last_run_event_wall >= idle_timeout_sec):
                break
            if (not seen_for_run) and (now - start_wall >= max(idle_timeout_sec * 3.0, 15.0)):
                break

        if not got_record_for_run_this_round and poll_interval_sec > 0:
            time.sleep(poll_interval_sec)

    return consume_and_join_events(
        events=collected,
        run_id=run_id,
        output_dir=output_dir,
        s3_bucket=s3_bucket,
        s3_client=s3_client,
        max_late_buffer=max_late_buffer,
        region=region,
    )


__all__ = [
    "IDLE_DISCARD_MAX_DELAY_SEC",
    "JoinResult",
    "PART_SUMMARY_ARROW_SCHEMA",
    "QUARANTINE_ARROW_SCHEMA",
    "consume_and_join_events",
    "consume_jsonl_and_join",
    "consume_kinesis_and_join",
]
