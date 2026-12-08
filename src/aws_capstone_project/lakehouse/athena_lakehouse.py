"""Glue DDL with Partition Projection, 1 GB Athena Workgroup, and as_of SQL (Phase P5)."""

from __future__ import annotations

import time
from typing import Any

import boto3
from botocore.exceptions import ClientError

from aws_capstone_project.config import (
    ATHENA_BYTES_SCAN_LIMIT,
    ATHENA_DATABASE,
    ATHENA_WORKGROUP,
    AWS_REGION,
)


def build_part_telemetry_ddl(bucket: str, database: str = ATHENA_DATABASE) -> str:
    """Return Athena DDL with run_id Partition Projection (no Glue Crawlers)."""
    return f"""
CREATE EXTERNAL TABLE IF NOT EXISTS {database}.part_telemetry (
    part_id string,
    batch_id string,
    parts_since_maintenance int,
    ts_enter double,
    ts_exit double,
    event_ts double,
    ingest_ts double,
    emit_ts double,
    image_key string,
    defect_score double,
    predicted_label string,
    defect int,
    overlap_flag boolean,
    partial_window boolean,
    complete boolean,
    spindle_temp_count int,
    spindle_temp_expected_count int,
    spindle_temp_mean double,
    spindle_temp_max double,
    spindle_temp_std double,
    feed_rate_count int,
    feed_rate_expected_count int,
    feed_rate_mean double,
    feed_rate_max double,
    feed_rate_std double,
    vibration_count int,
    vibration_expected_count int,
    vibration_mean double,
    vibration_max double,
    vibration_std double
)
PARTITIONED BY (run_id string)
STORED AS PARQUET
LOCATION 's3://{bucket}/lake/'
TBLPROPERTIES (
    'projection.enabled' = 'true',
    'projection.run_id.type' = 'injected',
    'storage.location.template' = 's3://{bucket}/lake/run_id=${{run_id}}/',
    'parquet.compress' = 'SNAPPY'
);
""".strip()


def build_as_of_batch_query(run_id: str, as_of: float, database: str = ATHENA_DATABASE) -> str:
    """Return parameterized as_of batch-comparison SQL (REV-02)."""
    return (
        f"SELECT batch_id, COUNT(*) AS n_parts, SUM(defect) AS n_defects, "
        f"AVG(CAST(defect AS DOUBLE)) AS defect_rate "
        f"FROM {database}.part_telemetry "
        f"WHERE run_id = '{run_id}' AND ts_enter <= {as_of} AND ingest_ts <= {as_of} "
        f"GROUP BY batch_id ORDER BY batch_id;"
    )


def ensure_athena_workgroup(
    athena_client: Any,
    bucket: str,
    workgroup: str = ATHENA_WORKGROUP,
) -> None:
    """Create or update Athena Workgroup enforcing 1 GB scan limit."""
    config = {
        "ResultConfiguration": {"OutputLocation": f"s3://{bucket}/athena-results/"},
        "EnforceWorkGroupConfiguration": True,
        "BytesScannedCutoffPerQuery": ATHENA_BYTES_SCAN_LIMIT,
    }
    try:
        athena_client.get_work_group(WorkGroup=workgroup)
        athena_client.update_work_group(WorkGroup=workgroup, ConfigurationUpdates=config)
    except ClientError:
        athena_client.create_work_group(Name=workgroup, Configuration=config)


def run_timed_query(
    sql: str,
    database: str = ATHENA_DATABASE,
    workgroup: str = ATHENA_WORKGROUP,
    region: str = AWS_REGION,
    client: Any | None = None,
) -> dict[str, Any]:
    """Execute an Athena SQL query and return latency_s and execution state."""
    athena = client or boto3.client("athena", region_name=region)
    t0 = time.perf_counter()
    qid = athena.start_query_execution(
        QueryString=sql,
        QueryExecutionContext={"Database": database},
        WorkGroup=workgroup,
    )["QueryExecutionId"]

    state = "QUEUED"
    while state in {"QUEUED", "RUNNING"}:
        desc = athena.get_query_execution(QueryExecutionId=qid)["QueryExecution"]
        state = desc["Status"]["State"]
        if state in {"QUEUED", "RUNNING"}:
            time.sleep(0.25)

    elapsed = time.perf_counter() - t0
    return {"query_execution_id": qid, "state": state, "latency_s": round(elapsed, 3)}
