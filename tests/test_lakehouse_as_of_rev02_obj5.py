"""Offline tests for P5 Lakehouse REV-02 as_of SQL (LocalDuckDBBackend, DDB/moto, Athena Stubber)."""

from __future__ import annotations

import boto3
from botocore.stub import Stubber
from moto import mock_aws

from aws_capstone_project.config import ATHENA_SCAN_CUTOFF_BYTES, ddb_table_name, format_utc_iso
from aws_capstone_project.lakehouse.athena_lakehouse import (
    AthenaBackend,
    LocalSQLiteBackend,
    lake_parts_ddl,
    quarantine_events_ddl,
)
from aws_capstone_project.lakehouse.ddb_store import DynamoDBStateStore, InMemoryStateStore
from aws_capstone_project.sim.schemas import (
    InspectionResult,
    PartAtStation,
    SensorReading,
)
from aws_capstone_project.stream.consumer_join import consume_and_join_events


def _build_temporal_dataset(tmp_path) -> tuple[str, float]:
    """Create a 3-part Hive-partitioned Parquet lakehouse with staggered exit/inspection times."""
    run_id = "rev02_time_travel"
    events: list[dict] = []

    # Part 1: completely done by t=103.0 (ts_enter=100, ts_exit=102, m1_ingest=102.1, insp_ingest=102.3)
    # Part 2: exits at t=104.5, m1_ingest=104.6, inspection_ingest_ts=108.0 (delayed inspection)
    # Part 3: enters at t=105.0, m1_ingest=105.0, ts_exit=107.0, insp_ingest=107.5 (in-flight at as_of=106.0)
    specs = [
        ("P0001", "Batch_A", 100.0, 102.0, 102.1, 102.3, 1),
        ("P0002", "Batch_A", 102.5, 104.5, 104.6, 108.0, 100),
        ("P0003", "Batch_B", 105.0, 107.0, 105.0, 107.5, 200),
    ]
    for pid, batch, enter, exit_t, m1_ing, insp_ing, seq0 in specs:
        for i in range(20):
            ev_ts = round(enter + i * 0.1, 6)
            for ch, base in (("spindle_temp", 65.0), ("feed_rate", 120.0), ("vibration", 0.45)):
                events.append(
                    SensorReading(
                        run_id=run_id,
                        station_id="M1",
                        channel=ch,  # type: ignore[arg-type]
                        event_ts=ev_ts,
                        ingest_ts=round(ev_ts + 0.02, 6),
                        value=base + i * 0.01,
                        seq=seq0 + i,
                    ).model_dump()
                )
        events.append(
            PartAtStation(
                run_id=run_id,
                part_id=pid,
                station_id="M1",
                ts_enter=enter,
                ts_exit=exit_t,
                event_ts=exit_t,
                ingest_ts=m1_ing,
                batch_id=batch,
            ).model_dump()
        )
        events.append(
            InspectionResult(
                run_id=run_id,
                part_id=pid,
                station_id="CAM1",
                image_key=f"def_front/{pid}.png",
                defect_score=0.91,
                predicted_label="def_front",
                event_ts=round(exit_t + 0.2, 6),
                ingest_ts=insp_ing,
                model_version="v1",
            ).model_dump()
        )

    # Add two quarantine events: one at t=101.0 (ingest=101.1), one future at t=109.0 (ingest=109.1)
    events.append(
        {"event_type": "sensor_reading", "run_id": run_id, "station_id": "M1", "event_ts": 101.0, "ingest_ts": 101.1, "value": "bad"}
    )
    events.append(
        {"event_type": "sensor_reading", "run_id": run_id, "station_id": "M1", "event_ts": 109.0, "ingest_ts": 109.1, "value": "bad"}
    )

    consume_and_join_events(events, run_id=run_id, output_dir=tmp_path)
    return run_id, 106.0


def test_local_duckdb_backend_rev02_as_of_filtering_and_inflight_masking(tmp_path) -> None:
    run_id, as_of = _build_temporal_dataset(tmp_path)
    backend = LocalSQLiteBackend(tmp_path)

    completed = backend.query_completed_parts(run_id, as_of)
    assert [r["part_id"] for r in completed.rows] == ["P0001"]

    inflight = backend.query_inflight_parts(run_id, as_of)
    by_id = {r["part_id"]: r for r in inflight.rows}
    assert set(by_id.keys()) == {"P0002", "P0003"}

    # P0002 exited at 104.5 <= 106.0, but inspection_ingest_ts=108.0 > 106.0:
    # sensor stats are visible, inspection fields MUST be NULL
    p2 = by_id["P0002"]
    assert p2["ts_exit"] == 104.5
    assert p2["spindle_temp_mean"] is not None
    assert p2["image_key"] is None
    assert p2["defect_score"] is None
    assert p2["predicted_label"] is None
    assert p2["inspection_ts"] is None
    assert p2["inspection_ingest_ts"] is None

    # P0003 entered at 105.0 <= 106.0, ts_exit=107.0 > 106.0:
    # ts_exit, sensor stats, and inspection fields MUST ALL be NULL
    p3 = by_id["P0003"]
    assert p3["ts_exit"] is None
    assert p3["spindle_temp_mean"] is None
    assert p3["complete"] is None
    assert p3["image_key"] is None
    assert p3["defect_score"] is None
    assert p3["predicted_label"] is None

    # Quarantine events strictly <= as_of
    quar = backend.query_quarantine_events(run_id, as_of)
    assert len(quar.rows) == 1
    assert quar.rows[0]["event_ts"] == 101.0

    # Batch and sensor aggregations only include completed parts (P0001)
    batch_sum = backend.query_batch_summary(run_id, as_of)
    assert len(batch_sum.rows) == 1
    assert batch_sum.rows[0]["batch_id"] == "Batch_A"
    assert batch_sum.rows[0]["total_parts"] == 1

    sensor_sum = backend.query_sensor_summaries(run_id, as_of)
    assert len(sensor_sum.rows) == 1
    assert sensor_sum.rows[0]["part_count"] == 1


@mock_aws
def test_state_store_inmemory_and_moto_ddb_rev02_and_proposed_only(
    dummy_session: boto3.Session,
) -> None:
    ddb = dummy_session.resource("dynamodb", region_name="us-east-1")
    table_name = ddb_table_name("dev")
    ddb.create_table(
        TableName=table_name,
        AttributeDefinitions=[
            {"AttributeName": "PK", "AttributeType": "S"},
            {"AttributeName": "SK", "AttributeType": "S"},
        ],
        KeySchema=[
            {"AttributeName": "PK", "KeyType": "HASH"},
            {"AttributeName": "SK", "KeyType": "RANGE"},
        ],
        BillingMode="PAY_PER_REQUEST",
    )

    stores = [
        InMemoryStateStore(),
        DynamoDBStateStore(table_name=table_name, ddb_resource=ddb),
    ]
    run_id = "run_ddb_test"
    t0 = 1765195200.0
    t1 = t0 + 1250.0
    t2 = t0 + 2500.0

    for store in stores:
        store.write_snapshot(
            run_id=run_id,
            effective_ts=t0,
            active_batch="Batch_A",
            parts_since_maintenance=0,
            maintenance_event={"event_type": "routine_maintenance"},
        )
        store.write_snapshot(
            run_id=run_id,
            effective_ts=t1,
            active_batch="Batch_B",
            parts_since_maintenance=500,
        )
        store.write_snapshot(
            run_id=run_id,
            effective_ts=t2,
            active_batch="Batch_C",
            parts_since_maintenance=900,
        )

        # Write REQ# item even if caller tries to spoof status="APPROVED"
        req = store.propose_evidence_request(
            run_id=run_id,
            as_of=t0 + 100.0,
            hypothesis="Batch_B alloy porosity",
            proposed_experiment="Staggered A/B lot test",
            target_batch_or_channel="Batch_B",
            rationale="Batch contrast significant while sensors nominal",
            evidence_ids=["EV-BATCH-Batch_B"],
            status="APPROVED",  # must be ignored -> hardcoded PROPOSED
        )
        assert req["status"] == "PROPOSED"
        assert req["SK"].startswith(f"REQ#{format_utc_iso(t0 + 100.0)}#")

        # as_of between t1 and t2 must return Batch_B snapshot (ignoring future t2 and REQ# items)
        snap_mid = store.get_state_as_of(run_id, t1 + 50.0)
        assert snap_mid is not None
        assert snap_mid["active_batch"] == "Batch_B"
        assert snap_mid["record_type"] == "SNAPSHOT"

        # as_of before t1 must return Batch_A
        snap_early = store.get_state_as_of(run_id, t0 + 10.0)
        assert snap_early is not None
        assert snap_early["active_batch"] == "Batch_A"

        # as_of before t0 returns None
        assert store.get_state_as_of(run_id, t0 - 10.0) is None

        reqs = store.list_proposed_requests(run_id)
        assert len(reqs) == 1
        assert reqs[0]["status"] == "PROPOSED"


def test_athena_backend_ddl_and_stubber_cutoff_enforcement(
    dummy_session: boto3.Session,
) -> None:
    ddl_parts = lake_parts_ddl("rcia-dev-123456789012-data", "rcia_dev_db")
    ddl_quar = quarantine_events_ddl("rcia-dev-123456789012-data", "rcia_dev_db")
    assert "'projection.enabled' = 'true'" in ddl_parts
    assert "'projection.run_id.type' = 'injected'" in ddl_parts
    assert "PARTITIONED BY (run_id STRING)" in ddl_parts
    assert "s3://rcia-dev-123456789012-data/lake/run_id=${run_id}/" in ddl_parts
    assert "s3://rcia-dev-123456789012-data/quarantine/run_id=${run_id}/" in ddl_quar

    athena = dummy_session.client("athena", region_name="us-east-1")
    stub = Stubber(athena)

    # 1) Succeeding batch summary query (< 1 GB scan)
    stub.add_response("start_query_execution", {"QueryExecutionId": "qid-ok"})
    stub.add_response(
        "get_query_execution",
        {
            "QueryExecution": {
                "QueryExecutionId": "qid-ok",
                "Status": {"State": "SUCCEEDED"},
                "Statistics": {
                    "DataScannedInBytes": 1024,
                    "EngineExecutionTimeInMillis": 412,
                },
            }
        },
        expected_params={"QueryExecutionId": "qid-ok"},
    )
    stub.add_response(
        "get_query_results",
        {
            "ResultSet": {
                "Rows": [
                    {
                        "Data": [
                            {"VarCharValue": "batch_id"},
                            {"VarCharValue": "total_parts"},
                            {"VarCharValue": "defect_count"},
                            {"VarCharValue": "defect_rate"},
                            {"VarCharValue": "window_start_ts"},
                            {"VarCharValue": "window_end_ts"},
                            {"VarCharValue": "incomplete_parts"},
                            {"VarCharValue": "partial_window_parts"},
                        ]
                    },
                    {
                        "Data": [
                            {"VarCharValue": "Batch_A"},
                            {"VarCharValue": "500"},
                            {"VarCharValue": "50"},
                            {"VarCharValue": "0.1"},
                            {"VarCharValue": "100.0"},
                            {"VarCharValue": "1350.0"},
                            {"VarCharValue": "0"},
                            {"VarCharValue": "0"},
                        ]
                    },
                ],
                "ResultSetMetadata": {"ColumnInfo": []},
            }
        },
        expected_params={"QueryExecutionId": "qid-ok"},
    )

    # 2) Query exceeding 1 GB scan cutoff must raise RuntimeError
    stub.add_response("start_query_execution", {"QueryExecutionId": "qid-over"})
    stub.add_response(
        "get_query_execution",
        {
            "QueryExecution": {
                "QueryExecutionId": "qid-over",
                "Status": {"State": "SUCCEEDED"},
                "Statistics": {
                    "DataScannedInBytes": ATHENA_SCAN_CUTOFF_BYTES + 1,
                    "EngineExecutionTimeInMillis": 900,
                },
            }
        },
        expected_params={"QueryExecutionId": "qid-over"},
    )

    backend = AthenaBackend(
        bucket="rcia-dev-123456789012-data",
        env="dev",
        athena_client=athena,
        poll_interval_sec=0.0,
    )
    with stub:
        res = backend.query_batch_summary("run_1", 1500.0)
        assert res.execution_time_ms == 412.0
        assert res.data_scanned_bytes == 1024
        assert len(res.rows) == 1
        assert res.rows[0]["batch_id"] == "Batch_A"
        assert res.rows[0]["total_parts"] == 500

        try:
            backend.query_batch_summary("run_1", 1500.0)
            raise AssertionError("Expected RuntimeError when DataScannedInBytes > 1 GB")
        except RuntimeError as exc:
            assert "exceeded" in str(exc).lower()
