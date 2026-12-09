"""P8 10-seed OBJ-4 evaluation runner and OBJ-5 metamorphic post-as_of test."""

from __future__ import annotations

import argparse
import json
import math
import sys
import tempfile
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import boto3
import pyarrow as pa
import pyarrow.parquet as pq

from aws_capstone_project.agent.scorer import score_run
from aws_capstone_project.agent.tools import (
    ToolContext,
    defect_rate_by_batch_and_window,
    hypothesis_scorer,
    maintenance_history,
    sensor_summaries,
)
from aws_capstone_project.config import (
    ATHENA_LATENCY_TARGET_MS,
    AWS_REGION,
    DEFAULT_ENV,
    EVAL_SEEDS,
    PARTS_PER_RUN,
    bucket_name,
    format_utc_iso,
)
from aws_capstone_project.lakehouse.athena_lakehouse import (
    AthenaBackend,
    LakehouseBackend,
    LocalSQLiteBackend,
)
from aws_capstone_project.lakehouse.ddb_store import (
    DynamoDBStateStore,
    InMemoryStateStore,
    StateStore,
)
from aws_capstone_project.sim.prediction_cache import PredictionCache
from aws_capstone_project.sim.simulator import simulate_run
from aws_capstone_project.stream.consumer_join import (
    PART_SUMMARY_ARROW_SCHEMA,
    QUARANTINE_ARROW_SCHEMA,
    consume_and_join_events,
)


def _normalize_for_comparison(obj: Any) -> Any:
    """Recursively normalize structures and strip wall-clock query timing fields."""
    if isinstance(obj, dict):
        cleaned: dict[str, Any] = {}
        for k in sorted(obj.keys()):
            if k in {"query_execution_time_ms", "execution_time_ms"}:
                continue
            cleaned[k] = _normalize_for_comparison(obj[k])
        return cleaned
    if isinstance(obj, (list, tuple)):
        return [_normalize_for_comparison(item) for item in obj]
    if isinstance(obj, float):
        if math.isnan(obj):
            return "__NaN__"
        return round(obj, 12)
    if hasattr(obj, "item") and not isinstance(obj, (bytes, str)):
        return _normalize_for_comparison(obj.item())
    return obj


def _evaluate_single_seed_expectation(scenario: str, scored: Mapping[str, Any]) -> tuple[str, str, bool]:
    if scenario == "S1":
        expected_status = "cause_ranked"
        expected_factor = "material_batch"
        ok = (
            scored.get("status") == expected_status
            and scored.get("top_ranked_factor") == expected_factor
        )
        return expected_status, expected_factor, ok

    if scenario == "S8":
        expected_status = "normal_variation"
        expected_factor = "normal_variation"
        ok = (
            scored.get("status") == expected_status
            and scored.get("top_ranked_factor") == expected_factor
        )
        return expected_status, expected_factor, ok

    raise ValueError(f"Unsupported scenario {scenario!r} in evaluation.")


def run_ten_seed_evaluation(
    *,
    mode: str = "offline",
    output_dir: str | Path | None = None,
    prediction_cache: PredictionCache | None = None,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    session: boto3.Session | None = None,
    lakehouse_backend: LakehouseBackend | None = None,
    state_backend: StateStore | None = None,
    num_parts: int = PARTS_PER_RUN,
    inject_faults: bool = True,
    seeds: Mapping[str, Sequence[int]] | None = None,
    write_report: bool = True,
    run_prefix: str = "eval",
) -> dict[str, Any]:
    """Run 5x S1 + 5x S8 evaluation across offline or live AWS backends (OBJ-4)."""
    if mode not in {"offline", "live"}:
        raise ValueError(f"mode must be 'offline' or 'live', got {mode!r}")

    target_seeds = seeds or EVAL_SEEDS
    cleanup_dir: tempfile.TemporaryDirectory[str] | None = None
    if output_dir is not None:
        root_dir = Path(output_dir)
        root_dir.mkdir(parents=True, exist_ok=True)
    else:
        cleanup_dir = tempfile.TemporaryDirectory(prefix="rcia_eval_")
        root_dir = Path(cleanup_dir.name)

    try:
        s3_bucket: str | None = None
        s3_client: Any | None = None

        if mode == "offline":
            cache = prediction_cache or PredictionCache.from_synthetic_715(seed=42)
            lh: LakehouseBackend = lakehouse_backend or LocalSQLiteBackend(root_dir)
            st_store: StateStore = state_backend or InMemoryStateStore()
        else:
            aws_session = session or boto3.Session(region_name=region)
            if (
                prediction_cache is None
                or lakehouse_backend is None
                or state_backend is None
            ):
                sts = aws_session.client("sts", region_name=region)
                account_id = sts.get_caller_identity()["Account"]
                s3_bucket = bucket_name(env, account_id)
                s3_client = aws_session.client("s3", region_name=region)
                cache = prediction_cache or PredictionCache.from_s3(
                    bucket=s3_bucket, s3_client=s3_client, region=region
                )
                lh = lakehouse_backend or AthenaBackend(
                    bucket=s3_bucket,
                    env=env,
                    region=region,
                    athena_client=aws_session.client("athena", region_name=region),
                )
                if lakehouse_backend is None and isinstance(lh, AthenaBackend):
                    lh.ensure_tables()
                st_store = state_backend or DynamoDBStateStore(
                    env=env,
                    region=region,
                    ddb_resource=aws_session.resource("dynamodb", region_name=region),
                )
            else:
                cache = prediction_cache
                lh = lakehouse_backend
                st_store = state_backend

        per_run: list[dict[str, Any]] = []
        stage_local = root_dir if (mode == "offline" or output_dir is not None) else None

        for scenario, seed_list in target_seeds.items():
            for seed in seed_list:
                run_id = f"{run_prefix}_{scenario.lower()}_seed{seed}"
                sim_res = simulate_run(
                    scenario=scenario,
                    seed=int(seed),
                    run_id=run_id,
                    prediction_cache=cache,
                    inject_faults=inject_faults,
                    num_parts=num_parts,
                )
                join_res = consume_and_join_events(
                    events=sim_res.events,
                    run_id=run_id,
                    output_dir=stage_local,
                    s3_bucket=s3_bucket,
                    s3_client=s3_client,
                    region=region,
                )
                for snap in sim_res.snapshots:
                    st_store.write_snapshot(
                        run_id=run_id,
                        effective_ts=float(snap["effective_ts"]),
                        active_batch=str(snap["active_batch"]),
                        parts_since_maintenance=int(snap["parts_since_maintenance"]),
                        maintenance_event=snap.get("maintenance_event"),
                    )

                as_of = max(float(ev["ingest_ts"]) for ev in sim_res.events) + 1.0
                completed_res = lh.query_completed_parts(run_id, as_of)
                batch_res = lh.query_batch_summary(run_id, as_of)
                scored = score_run(completed_res.dataframe)

                expected_status, expected_factor, is_correct = _evaluate_single_seed_expectation(
                    scenario, scored
                )
                cusum = scored["cusum"]

                per_run.append(
                    {
                        "run_id": run_id,
                        "scenario": scenario,
                        "seed": int(seed),
                        "as_of": as_of,
                        "as_of_iso": format_utc_iso(as_of),
                        "n_parts": int(scored["n_parts"]),
                        "n_defects": int(scored["n_defects"]),
                        "defect_rate": float(scored["defect_rate"]),
                        "quarantine_rows": int(len(join_res.quarantine_df)),
                        "status": str(scored["status"]),
                        "top_ranked_factor": str(scored["top_ranked_factor"]),
                        "expected_status": expected_status,
                        "expected_top_factor": expected_factor,
                        "correct": bool(is_correct),
                        "cusum_alarm": bool(cusum["alarm_triggered"]),
                        "cusum_max": float(cusum["max_cusum"]),
                        "cusum_h": float(cusum["h"]),
                        "completed_query_ms": round(float(completed_res.execution_time_ms), 3),
                        "batch_query_ms": round(float(batch_res.execution_time_ms), 3),
                        "data_scanned_bytes": int(batch_res.data_scanned_bytes),
                        "backend": batch_res.backend,
                    }
                )

        total_runs = len(per_run)
        correct_runs = sum(1 for r in per_run if r["correct"])
        required_correct = max(1, math.ceil(0.9 * total_runs)) if total_runs > 0 else 0
        obj4_passed = (total_runs > 0) and (correct_runs >= required_correct)

        s1_runs = [r for r in per_run if r["scenario"] == "S1"]
        s8_runs = [r for r in per_run if r["scenario"] == "S8"]
        s8_cusum_false_alarms = sum(1 for r in s8_runs if r["cusum_alarm"])
        s8_fpr = (s8_cusum_false_alarms / len(s8_runs)) if s8_runs else 0.0
        max_batch_query_ms = max((r["batch_query_ms"] for r in per_run), default=0.0)
        avg_batch_query_ms = (
            sum(r["batch_query_ms"] for r in per_run) / total_runs if total_runs else 0.0
        )

        report: dict[str, Any] = {
            "mode": mode,
            "total_runs": total_runs,
            "correct_runs": correct_runs,
            "required_correct": required_correct,
            "accuracy": (correct_runs / total_runs) if total_runs else 0.0,
            "obj4_passed": obj4_passed,
            "s1_correct": sum(1 for r in s1_runs if r["correct"]),
            "s1_total": len(s1_runs),
            "s8_correct": sum(1 for r in s8_runs if r["correct"]),
            "s8_total": len(s8_runs),
            "s8_cusum_false_alarms": s8_cusum_false_alarms,
            "s8_cusum_fpr": s8_fpr,
            "obj3_max_batch_query_ms": round(max_batch_query_ms, 3),
            "obj3_avg_batch_query_ms": round(avg_batch_query_ms, 3),
            "obj3_latency_ok": max_batch_query_ms <= ATHENA_LATENCY_TARGET_MS,
            "per_run": per_run,
        }

        if output_dir is not None and write_report:
            report_path = Path(output_dir) / "eval_report.json"
            report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
            report["report_path"] = str(report_path)

        return report
    finally:
        if cleanup_dir is not None:
            cleanup_dir.cleanup()


def _capture_as_of_outputs(
    lh: LocalSQLiteBackend,
    state_store: InMemoryStateStore,
    run_id: str,
    as_of: float,
) -> dict[str, Any]:
    ctx = ToolContext(
        run_id=run_id,
        as_of=as_of,
        lakehouse_backend=lh,
        state_backend=state_store,
    )
    defect_rate = defect_rate_by_batch_and_window(ctx, {})
    sensors = sensor_summaries(ctx, {})
    maint = maintenance_history(ctx, {})
    scorer = hypothesis_scorer(ctx, {})

    completed = lh.query_completed_parts(run_id, as_of).rows
    inflight = lh.query_inflight_parts(run_id, as_of).rows
    quarantine = lh.query_quarantine_events(run_id, as_of).rows
    ddb_state = state_store.get_state_as_of(run_id, as_of)

    return _normalize_for_comparison(
        {
            "defect_rate": defect_rate,
            "sensors": sensors,
            "maintenance_history": maint,
            "hypothesis_scorer": scorer,
            "completed_parts": completed,
            "inflight_parts": inflight,
            "quarantine_events": quarantine,
            "ddb_state_as_of": ddb_state,
            "evidence_pool_keys": sorted(ctx.evidence_pool.keys()),
        }
    )


def run_obj5_metamorphic_test(
    *,
    scenario: str = "S1",
    seed: int = 11,
    num_parts: int = PARTS_PER_RUN,
    as_of_part_index: int = 750,
    output_dir: str | Path | None = None,
    prediction_cache: PredictionCache | None = None,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Verify OBJ-5 temporal as_of invariance after injecting future lake/quarantine/DDB rows."""
    cleanup_dir: tempfile.TemporaryDirectory[str] | None = None
    if output_dir is not None:
        work_dir = Path(output_dir)
        work_dir.mkdir(parents=True, exist_ok=True)
    else:
        cleanup_dir = tempfile.TemporaryDirectory(prefix="rcia_obj5_")
        work_dir = Path(cleanup_dir.name)

    try:
        cache = prediction_cache or PredictionCache.from_synthetic_715(seed=42)
        resolved_run_id = run_id or f"obj5_{scenario.lower()}_seed{seed}"
        sim_res = simulate_run(
            scenario=scenario,
            seed=seed,
            run_id=resolved_run_id,
            prediction_cache=cache,
            inject_faults=True,
            num_parts=num_parts,
        )
        join_res = consume_and_join_events(
            events=sim_res.events,
            run_id=resolved_run_id,
            output_dir=work_dir,
        )
        state_store = InMemoryStateStore()
        for snap in sim_res.snapshots:
            state_store.write_snapshot(
                run_id=resolved_run_id,
                effective_ts=float(snap["effective_ts"]),
                active_batch=str(snap["active_batch"]),
                parts_since_maintenance=int(snap["parts_since_maintenance"]),
                maintenance_event=snap.get("maintenance_event"),
            )

        manifest = sim_res.oracle_manifest
        if len(manifest) >= 3:
            idx = min(max(1, as_of_part_index), len(manifest) - 2)
            # Between m1_ingest_ts (ts_exit+0.1) and inspection_ingest_ts (ts_exit+0.3):
            # manifest[0..idx-1] completed, manifest[idx] in-flight/uninspected (masked NULLs)
            as_of = round(manifest[idx].ts_exit + 0.15, 6)
        else:
            as_of = round(manifest[-1].ts_exit + 0.5, 6)

        lh = LocalSQLiteBackend(work_dir)
        before = _capture_as_of_outputs(lh, state_store, resolved_run_id, as_of)

        # Inject post-as_of future part_summary rows (extreme values to catch any leakage)
        assert join_res.part_summary_path is not None
        existing_parts_table = pq.read_table(join_res.part_summary_path)
        future_part_rows = [
            {
                "part_id": f"P_FUTURE_{i:04d}",
                "batch_id": "Batch_FUTURE",
                "ts_enter": round(as_of + 10.0 + i * 3.0, 6),
                "ts_exit": round(as_of + 12.0 + i * 3.0, 6),
                "m1_ingest_ts": round(as_of + 12.1 + i * 3.0, 6),
                "image_key": "def_front/future_leak_probe.jpeg",
                "defect_score": 0.999,
                "predicted_label": "def_front",
                "model_version": "future-probe-v1",
                "inspection_ts": round(as_of + 12.2 + i * 3.0, 6),
                "inspection_ingest_ts": round(as_of + 12.3 + i * 3.0, 6),
                "parts_since_maintenance": 9000 + i,
                "complete": True,
                "partial_window": False,
                "overlap_flag": False,
                "late_reading_count": 0,
                "spindle_temp_mean": 999.0,
                "spindle_temp_max": 1005.0,
                "spindle_temp_std": 1.0,
                "spindle_temp_count": 20,
                "spindle_temp_expected_count": 20,
                "feed_rate_mean": 500.0,
                "feed_rate_max": 510.0,
                "feed_rate_std": 2.0,
                "feed_rate_count": 20,
                "feed_rate_expected_count": 20,
                "vibration_mean": 9.9,
                "vibration_max": 10.2,
                "vibration_std": 0.1,
                "vibration_count": 20,
                "vibration_expected_count": 20,
            }
            for i in range(1, 4)
        ]
        future_parts_table = pa.Table.from_pylist(future_part_rows, schema=PART_SUMMARY_ARROW_SCHEMA)
        combined_parts = pa.concat_tables([existing_parts_table, future_parts_table])
        pq.write_table(combined_parts, join_res.part_summary_path, compression="snappy")

        # Inject post-as_of future quarantine rows
        assert join_res.quarantine_path is not None
        existing_quar_table = pq.read_table(join_res.quarantine_path)
        future_quar_rows = [
            {
                "event_type": "sensor_reading",
                "reason_code": "LATE_SENSOR_READING",
                "part_id": "P_FUTURE_0001",
                "station_id": "M1",
                "channel": "spindle_temp",
                "seq": 999000 + i,
                "event_ts": round(as_of + 11.0 + i, 6),
                "ingest_ts": round(as_of + 15.0 + i, 6),
                "payload_json": json.dumps({"future": True, "idx": i}),
            }
            for i in range(1, 3)
        ]
        future_quar_table = pa.Table.from_pylist(future_quar_rows, schema=QUARANTINE_ARROW_SCHEMA)
        combined_quar = pa.concat_tables([existing_quar_table, future_quar_table])
        pq.write_table(combined_quar, join_res.quarantine_path, compression="snappy")

        # Inject future DynamoDB SNAP#<future_ts> snapshot
        future_snap_ts = round(as_of + 25.0, 6)
        state_store.write_snapshot(
            run_id=resolved_run_id,
            effective_ts=future_snap_ts,
            active_batch="Batch_FUTURE",
            parts_since_maintenance=9999,
            maintenance_event={
                "event_type": "routine_maintenance",
                "station_id": "M1",
                "maintenance_ts": round(as_of + 24.0, 6),
                "description": "Post-as_of future maintenance probe",
            },
        )

        after = _capture_as_of_outputs(lh, state_store, resolved_run_id, as_of)

        diffs: dict[str, Any] = {}
        for section in before:
            if before[section] != after[section]:
                diffs[section] = {
                    "before_len": len(before[section]) if isinstance(before[section], (list, dict)) else None,
                    "after_len": len(after[section]) if isinstance(after[section], (list, dict)) else None,
                }

        obj5_invariant = len(diffs) == 0
        return {
            "obj5_invariant": obj5_invariant,
            "run_id": resolved_run_id,
            "as_of": as_of,
            "as_of_iso": format_utc_iso(as_of),
            "before_completed_count": len(before["completed_parts"]),
            "after_completed_count": len(after["completed_parts"]),
            "before_inflight_count": len(before["inflight_parts"]),
            "after_inflight_count": len(after["inflight_parts"]),
            "before_quarantine_count": len(before["quarantine_events"]),
            "after_quarantine_count": len(after["quarantine_events"]),
            "injected_future_parts": len(future_part_rows),
            "injected_future_quarantine": len(future_quar_rows),
            "injected_future_snapshots": 1,
            "active_batch_as_of": (before["ddb_state_as_of"] or {}).get("active_batch"),
            "diffs": diffs,
        }
    finally:
        if cleanup_dir is not None:
            cleanup_dir.cleanup()


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="aws-capstone-eval",
        description="Execute 10-seed OBJ-4 evaluation and OBJ-5 metamorphic as_of suite.",
    )
    parser.add_argument(
        "--mode",
        choices=("offline", "live"),
        default="offline",
        help="Execution mode (default: offline).",
    )
    parser.add_argument("--env", default=DEFAULT_ENV, help="AWS environment prefix (default: dev).")
    parser.add_argument("--region", default=AWS_REGION, help="AWS region (default: us-east-1).")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory to store staged Parquet and eval_report.json.",
    )
    parser.add_argument(
        "--num-parts",
        type=int,
        default=PARTS_PER_RUN,
        help="Parts per simulated run (default: 1000).",
    )
    parser.add_argument(
        "--prediction-cache",
        default=None,
        help="Optional path or s3:// URI to cached_715_scores.json.",
    )
    parser.add_argument(
        "--skip-obj5",
        action="store_true",
        help="Skip OBJ-5 metamorphic post-as_of check.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    cache = (
        PredictionCache.load(source=args.prediction_cache, region=args.region)
        if args.prediction_cache
        else None
    )
    eval_report = run_ten_seed_evaluation(
        mode=args.mode,
        output_dir=args.output_dir,
        prediction_cache=cache,
        env=args.env,
        region=args.region,
        num_parts=args.num_parts,
    )
    obj5_report: dict[str, Any] | None = None
    if not args.skip_obj5:
        obj5_report = run_obj5_metamorphic_test(
            num_parts=args.num_parts,
            prediction_cache=cache,
        )

    combined = {
        "obj4_evaluation": eval_report,
        "obj5_metamorphic": obj5_report,
    }
    print(json.dumps(combined, indent=2))
    obj4_ok = bool(eval_report.get("obj4_passed", False))
    obj5_ok = True if obj5_report is None else bool(obj5_report.get("obj5_invariant", False))
    return 0 if (obj4_ok and obj5_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
