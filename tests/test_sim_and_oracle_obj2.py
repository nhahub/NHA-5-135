"""Offline tests for P2 Simulator, PredictionCache (453/262), Clean-Manifest Oracle & OBJ-2."""

from __future__ import annotations

import json
import math
from pathlib import Path

import boto3
import numpy as np
from moto import mock_aws

from aws_capstone_project.sim.oracle import (
    evaluate_linkage,
    read_manifest_jsonl,
    write_manifest_jsonl,
)
from aws_capstone_project.sim.prediction_cache import (
    SYNTHETIC_DEF_COUNT,
    SYNTHETIC_OK_COUNT,
    SYNTHETIC_TOTAL_COUNT,
    PredictionCache,
)
from aws_capstone_project.sim.simulator import simulate_run
from aws_capstone_project.stream.consumer_join import consume_and_join_events


def test_prediction_cache_synthetic_453_262_and_class_conditional_sampling(
    tmp_path: Path,
) -> None:
    cache = PredictionCache.from_synthetic_715(seed=42)
    assert len(cache) == SYNTHETIC_TOTAL_COUNT == 715
    assert len(cache.def_front_entries) == SYNTHETIC_DEF_COUNT == 453
    assert len(cache.ok_front_entries) == SYNTHETIC_OK_COUNT == 262

    metrics = cache.metrics_summary()
    assert metrics["precision"] >= 0.88
    assert metrics["recall"] >= 0.85
    assert metrics["fpr"] <= 0.02
    assert metrics["f1"] >= 0.96

    rng = np.random.default_rng(123)
    for _ in range(30):
        d = cache.sample_for_part(is_defect=True, rng=rng)
        ok = cache.sample_for_part(is_defect=False, rng=rng)
        assert d.true_label == "def_front"
        assert ok.true_label == "ok_front"

    json_path = tmp_path / "cached_715_scores.json"
    cache.to_json(json_path)
    reloaded = PredictionCache.load(json_path)
    assert len(reloaded) == 715
    assert reloaded.entries == cache.entries


@mock_aws
def test_prediction_cache_from_s3_moto(dummy_session: boto3.Session) -> None:
    s3 = dummy_session.client("s3", region_name="us-east-1")
    bucket = "rcia-dev-123456789012-data"
    s3.create_bucket(Bucket=bucket)

    cache = PredictionCache.from_synthetic_715(seed=99)
    s3.put_object(
        Bucket=bucket,
        Key="raw/cached_715_scores.json",
        Body=json.dumps([e.to_dict() for e in cache.entries]).encode("utf-8"),
    )
    loaded = PredictionCache.load(f"s3://{bucket}/raw/cached_715_scores.json", s3_client=s3)
    assert len(loaded) == 715
    assert len(loaded.def_front_entries) == 453
    assert len(loaded.ok_front_entries) == 262


def test_s1_and_s8_1000_part_clean_simulation_and_obj2_100_percent_linkage(
    tmp_path: Path,
) -> None:
    for scenario, seed in (("S1", 11), ("S8", 66)):
        sim = simulate_run(scenario=scenario, seed=seed, inject_faults=False)
        assert len(sim.oracle_manifest) == 1000
        # 1000 parts * (5 idle*3 + 20 dwell*3 + 1 PartAtStation + 1 InspectionResult) = 77,000 events
        assert len(sim.events) == 77_000

        # Pre-run routine maintenance event precedes part 1
        assert sim.maintenance_ts < sim.oracle_manifest[0].ts_enter
        assert [r.parts_since_maintenance for r in sim.oracle_manifest] == list(range(1, 1001))

        if scenario == "S1":
            assert len(sim.snapshots) == 2
            assert sim.snapshots[0]["active_batch"] == "Batch_A"
            assert sim.snapshots[1]["active_batch"] == "Batch_B"
            assert sim.oracle_manifest[0].batch_id == "Batch_A"
            assert sim.oracle_manifest[499].batch_id == "Batch_A"
            assert sim.oracle_manifest[500].batch_id == "Batch_B"
        else:
            assert len(sim.snapshots) == 1
            assert all(r.batch_id == "Batch_A" for r in sim.oracle_manifest)

        # Verify event stream is chronologically sorted by (ingest_ts, event_ts)
        keys = [(e["ingest_ts"], e["event_ts"]) for e in sim.events]
        assert keys == sorted(keys)

        # Roundtrip JSONL oracle manifest
        manifest_path = tmp_path / f"{sim.run_id}_manifest.jsonl"
        write_manifest_jsonl(sim.oracle_manifest, manifest_path)
        reloaded_manifest = read_manifest_jsonl(manifest_path)
        assert reloaded_manifest == sim.oracle_manifest

        # Clean consumer join achieves OBJ-2 100% linkage (ddof=1, abs_tol=1e-9)
        join_res = consume_and_join_events(events=sim.events, run_id=sim.run_id)
        assert len(join_res.part_summary_df) == 1000
        assert len(join_res.quarantine_df) == 0
        assert join_res.benign_idle_discarded == 1000 * 5 * 3  # 15,000 clean 0.5 s idle readings

        linkage = evaluate_linkage(reloaded_manifest, join_res.part_summary_df, abs_tol=1e-9)
        assert linkage["linkage_ok"] is True
        assert math.isclose(linkage["precision"], 1.0, abs_tol=1e-12)
        assert math.isclose(linkage["recall"], 1.0, abs_tol=1e-12)
        assert linkage["attr_mismatches_count"] == 0
        assert linkage["stat_mismatches_count"] == 0
        assert linkage["exact_stat_matches"] == linkage["total_stat_checks"]


def test_fault_injection_is_post_manifest(tmp_path: Path) -> None:
    clean_sim = simulate_run(scenario="S1", seed=101, inject_faults=False)
    faulty_sim = simulate_run(scenario="S1", seed=101, inject_faults=True)

    # Pre-fault oracle manifest must be identical regardless of fault injection
    assert faulty_sim.oracle_manifest == clean_sim.oracle_manifest
    assert faulty_sim.fault_summary["dropped_missing"] > 0
    assert faulty_sim.fault_summary["late_buffered"] > 0
    assert faulty_sim.fault_summary["late_post_watermark"] > 0
    assert faulty_sim.fault_summary["duplicates"] > 0

    join_res = consume_and_join_events(events=clean_sim.events, run_id=clean_sim.run_id, output_dir=tmp_path)
    assert evaluate_linkage(clean_sim.oracle_manifest, join_res.part_summary_df, abs_tol=1e-9)["linkage_ok"] is True
    assert (tmp_path / "lake" / f"run_id={clean_sim.run_id}" / "part_summary.parquet").is_file()
