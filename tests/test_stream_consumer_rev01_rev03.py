"""Offline tests for P4 Stream Consumer & Join (REV-01, REV-03 Option A, Parquet, moto Kinesis)."""

from __future__ import annotations

import math
from pathlib import Path

import boto3
import numpy as np
import pyarrow.parquet as pq
from moto import mock_aws

from aws_capstone_project.config import CHANNELS
from aws_capstone_project.sim.schemas import (
    InspectionResult,
    PartAtStation,
    SensorReading,
)
from aws_capstone_project.sim.simulator import simulate_run
from aws_capstone_project.stream.consumer_join import (
    consume_and_join_events,
    consume_kinesis_and_join,
)
from aws_capstone_project.stream.kinesis_producer import produce_events_to_kinesis


def _make_part_events(
    *,
    run_id: str,
    part_id: str,
    batch_id: str,
    ts_enter: float,
    ts_exit: float,
    seq_start: int,
    channels: tuple[str, ...] = CHANNELS,
    samples_per_ch: int = 20,
    base_val: float = 10.0,
) -> list[dict]:
    events: list[dict] = []
    for i in range(samples_per_ch):
        ev_ts = round(ts_enter + i * 0.1, 6)
        for ch_idx, ch in enumerate(channels):
            events.append(
                SensorReading(
                    run_id=run_id,
                    station_id="M1",
                    channel=ch,  # type: ignore[arg-type]
                    event_ts=ev_ts,
                    ingest_ts=round(ev_ts + 0.02, 6),
                    value=base_val + ch_idx + i * 0.1,
                    seq=seq_start + i,
                ).model_dump()
            )
    events.append(
        PartAtStation(
            run_id=run_id,
            part_id=part_id,
            station_id="M1",
            ts_enter=ts_enter,
            ts_exit=ts_exit,
            event_ts=ts_exit,
            ingest_ts=round(ts_exit + 0.1, 6),
            batch_id=batch_id,
        ).model_dump()
    )
    events.append(
        InspectionResult(
            run_id=run_id,
            part_id=part_id,
            station_id="CAM1",
            image_key=f"ok_front/{part_id}.png",
            defect_score=0.05,
            predicted_label="ok_front",
            event_ts=round(ts_exit + 0.2, 6),
            ingest_ts=round(ts_exit + 0.3, 6),
            model_version="test-v1",
        ).model_dump()
    )
    return events


def test_rev01_dedup_keeps_earliest_ingest_ts_regardless_of_arrival_order(tmp_path: Path) -> None:
    run_id = "rev01_dedup_run"
    events = _make_part_events(
        run_id=run_id, part_id="P0001", batch_id="Batch_A", ts_enter=100.0, ts_exit=102.0, seq_start=1
    )
    # Replace first spindle_temp reading with later arrival first, then earlier canonical arrival
    first_sr = next(
        e for e in events if e["event_type"] == "sensor_reading" and e["channel"] == "spindle_temp"
    )
    later_copy = dict(first_sr)
    later_copy["ingest_ts"] = first_sr["ingest_ts"] + 3.0
    later_copy["value"] = 9999.0  # must NOT win

    reordered = [later_copy] + events
    res = consume_and_join_events(reordered, run_id=run_id, output_dir=tmp_path)

    assert res.duplicate_events == 1
    assert (res.quarantine_df["reason_code"] == "DUPLICATE_EVENT").sum() == 1
    row = res.part_summary_df.iloc[0]
    # Earliest ingest_ts had original value (10.0), not 9999.0
    assert row["spindle_temp_max"] < 15.0
    assert bool(row["complete"]) is True


def test_rev03_option_a_watermark_late_readings_idle_gap_overlap_and_zero_imputation(
    tmp_path: Path,
) -> None:
    run_id = "rev03_run"
    # Part 1: complete, with 1 late sensor reading (ingest_ts = ts_exit + 4.0)
    # and 1 late sensor reading (ingest_ts = ts_exit + 12.0 > 10s watermark)
    p1_events = _make_part_events(
        run_id=run_id, part_id="P0001", batch_id="Batch_A", ts_enter=100.0, ts_exit=102.0, seq_start=10
    )
    for ev in p1_events:
        if ev["event_type"] == "sensor_reading" and ev["channel"] == "spindle_temp" and ev["seq"] == 10:
            ev["ingest_ts"] = 106.0  # ts_exit + 4.0 (late inside 10s hold buffer)
        if ev["event_type"] == "sensor_reading" and ev["channel"] == "spindle_temp" and ev["seq"] == 11:
            ev["ingest_ts"] = 114.0  # ts_exit + 12.0 (late post-watermark)

    # Benign 0.5 s idle-gap reading before P0001 (outside [100, 102), ingest_ts <= event_ts + 2.0)
    idle_ev = SensorReading(
        run_id=run_id,
        station_id="M1",
        channel="spindle_temp",
        event_ts=99.7,
        ingest_ts=99.75,
        value=65.0,
        seq=1,
    ).model_dump()

    # Unmatched delayed sensor reading outside all windows (ingest_ts > event_ts + 2.0)
    unmatched_ev = SensorReading(
        run_id=run_id,
        station_id="M1",
        channel="spindle_temp",
        event_ts=99.6,
        ingest_ts=105.0,
        value=65.0,
        seq=2,
    ).model_dump()

    # Part 2: missing ALL vibration readings (count == 0 -> NaN zero imputation) + partial feed_rate
    p2_events = _make_part_events(
        run_id=run_id,
        part_id="P0002",
        batch_id="Batch_A",
        ts_enter=120.0,
        ts_exit=122.0,
        seq_start=100,
        channels=("spindle_temp", "feed_rate"),  # vibration omitted completely
    )
    # Drop 2 feed_rate samples to make feed_rate partial (18/20)
    dropped = 0
    filtered_p2: list[dict] = []
    for ev in p2_events:
        if ev["event_type"] == "sensor_reading" and ev["channel"] == "feed_rate" and dropped < 2:
            dropped += 1
            continue
        filtered_p2.append(ev)

    # Part 3: overlaps Part 2 [121.0, 123.0) -> quarantined as OVERLAPPING_WINDOW, Part 2 flagged
    overlap_part = PartAtStation(
        run_id=run_id,
        part_id="P0003",
        station_id="M1",
        ts_enter=121.0,
        ts_exit=123.0,
        event_ts=123.0,
        ingest_ts=123.1,
        batch_id="Batch_A",
    ).model_dump()

    # Malformed sensor event -> INVALID_OR_UNMATCHED
    malformed_ev = {"event_type": "sensor_reading", "run_id": run_id, "station_id": "M1", "value": "bad"}

    all_events = [idle_ev, unmatched_ev, *p1_events, *filtered_p2, overlap_part, malformed_ev]
    res = consume_and_join_events(all_events, run_id=run_id, output_dir=tmp_path)

    assert res.benign_idle_discarded == 1
    assert res.late_sensor_readings == 2
    assert res.overlapping_windows == 1
    assert res.invalid_or_unmatched >= 2  # unmatched_ev + malformed_ev

    df = res.part_summary_df.set_index("part_id")
    # P0001: 2 late readings quarantined -> complete=False, partial_window=True (18/20 spindle_temp)
    p1 = df.loc["P0001"]
    assert bool(p1["complete"]) is False
    assert int(p1["late_reading_count"]) == 2
    assert int(p1["spindle_temp_count"]) == 18
    assert bool(p1["partial_window"]) is True

    # P0002: zero imputation for vibration (count==0 -> NaN mean/max/std), partial_window=True, overlap_flag=True
    # Note: 2 feed_rate samples were dropped before join, and 10 samples in [121.0, 122.0) overlap P0003 [121.0, 123.0)
    # so they are quarantined as OVERLAPPING_WINDOW, leaving 8 non-overlapping readings.
    p2 = df.loc["P0002"]
    assert int(p2["vibration_count"]) == 0
    assert math.isnan(float(p2["vibration_mean"]))
    assert math.isnan(float(p2["vibration_max"]))
    assert math.isnan(float(p2["vibration_std"]))
    assert int(p2["feed_rate_count"]) == 8
    assert bool(p2["partial_window"]) is True
    assert bool(p2["overlap_flag"]) is True
    assert bool(p2["complete"]) is False

    # Quarantine reason codes check
    q_reasons = set(res.quarantine_df["reason_code"].tolist())
    assert {"LATE_SENSOR_READING", "OVERLAPPING_WINDOW", "INVALID_OR_UNMATCHED"}.issubset(
        q_reasons
    )

    # Verify Snappy Parquet files exist and OMIT run_id column
    assert res.part_summary_path is not None and res.part_summary_path.is_file()
    assert res.quarantine_path is not None and res.quarantine_path.is_file()
    part_meta = pq.read_metadata(res.part_summary_path)
    assert part_meta.row_group(0).column(0).compression == "SNAPPY"
    assert "run_id" not in pq.read_schema(res.part_summary_path).names
    assert "run_id" not in pq.read_schema(res.quarantine_path).names


@mock_aws
def test_kinesis_producer_to_consumer_roundtrip_moto(
    tmp_path: Path, dummy_session: boto3.Session
) -> None:
    kinesis = dummy_session.client("kinesis", region_name="us-east-1")
    s3 = dummy_session.client("s3", region_name="us-east-1")
    stream_name = "rcia-dev-events"
    bucket = "rcia-dev-123456789012-data"
    kinesis.create_stream(StreamName=stream_name, ShardCount=1)
    s3.create_bucket(Bucket=bucket)

    sim = simulate_run(scenario="S1", seed=11, num_parts=12, inject_faults=True)
    prod_stats = produce_events_to_kinesis(
        events=sim.events,
        stream_name=stream_name,
        kinesis_client=kinesis,
        batch_size=500,
        rate_limit_rps=0.0,  # no sleep in offline test
        send_run_end=True,
        run_id=sim.run_id,
    )
    assert prod_stats["run_end_sent"] is True
    assert prod_stats["records_sent"] == len(sim.events) + 1

    join_res = consume_kinesis_and_join(
        stream_name=stream_name,
        run_id=sim.run_id,
        kinesis_client=kinesis,
        output_dir=tmp_path,
        s3_bucket=bucket,
        s3_client=s3,
        poll_interval_sec=0.0,
    )
    assert len(join_res.part_summary_df) == 12
    assert join_res.part_summary_s3_uri == f"s3://{bucket}/lake/run_id={sim.run_id}/part_summary.parquet"
    assert join_res.quarantine_s3_uri == f"s3://{bucket}/quarantine/run_id={sim.run_id}/quarantine.parquet"

    # Confirm S3 objects exist
    assert s3.head_object(Bucket=bucket, Key=f"lake/run_id={sim.run_id}/part_summary.parquet")
    assert s3.head_object(Bucket=bucket, Key=f"quarantine/run_id={sim.run_id}/quarantine.parquet")
