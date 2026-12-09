"""P5 Athena & local SQLite lakehouse with Partition Projection and REV-02 as_of SQL."""

from __future__ import annotations

import math
import re
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

import boto3
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from aws_capstone_project.config import (
    ATHENA_SCAN_CUTOFF_BYTES,
    AWS_REGION,
    CHANNELS,
    DEFAULT_ENV,
    athena_workgroup_name,
    glue_db_name,
)

_SAFE_RUN_ID_RE = re.compile(r"^[A-Za-z0-9_.:-]+$")
_NAMED_PARAM_RE = re.compile(r":([a-zA-Z_][a-zA-Z0-9_]*)")

# Exact Parquet schemas (run_id is Hive partition key ONLY, omitted from Parquet files)
LAKE_PARTS_COLUMNS: tuple[tuple[str, str], ...] = (
    ("part_id", "STRING"),
    ("batch_id", "STRING"),
    ("ts_enter", "DOUBLE"),
    ("ts_exit", "DOUBLE"),
    ("m1_ingest_ts", "DOUBLE"),
    ("image_key", "STRING"),
    ("defect_score", "DOUBLE"),
    ("predicted_label", "STRING"),
    ("model_version", "STRING"),
    ("inspection_ts", "DOUBLE"),
    ("inspection_ingest_ts", "DOUBLE"),
    ("parts_since_maintenance", "BIGINT"),
    ("complete", "BOOLEAN"),
    ("partial_window", "BOOLEAN"),
    ("overlap_flag", "BOOLEAN"),
    ("late_reading_count", "BIGINT"),
    ("spindle_temp_mean", "DOUBLE"),
    ("spindle_temp_max", "DOUBLE"),
    ("spindle_temp_std", "DOUBLE"),
    ("spindle_temp_count", "BIGINT"),
    ("spindle_temp_expected_count", "BIGINT"),
    ("feed_rate_mean", "DOUBLE"),
    ("feed_rate_max", "DOUBLE"),
    ("feed_rate_std", "DOUBLE"),
    ("feed_rate_count", "BIGINT"),
    ("feed_rate_expected_count", "BIGINT"),
    ("vibration_mean", "DOUBLE"),
    ("vibration_max", "DOUBLE"),
    ("vibration_std", "DOUBLE"),
    ("vibration_count", "BIGINT"),
    ("vibration_expected_count", "BIGINT"),
)

QUARANTINE_EVENTS_COLUMNS: tuple[tuple[str, str], ...] = (
    ("event_type", "STRING"),
    ("reason_code", "STRING"),
    ("part_id", "STRING"),
    ("station_id", "STRING"),
    ("channel", "STRING"),
    ("seq", "BIGINT"),
    ("event_ts", "DOUBLE"),
    ("ingest_ts", "DOUBLE"),
    ("payload_json", "STRING"),
)

_ATHENA_TO_ARROW: dict[str, pa.DataType] = {
    "STRING": pa.string(),
    "DOUBLE": pa.float64(),
    "BIGINT": pa.int64(),
    "BOOLEAN": pa.bool_(),
}

_COLUMN_PYTHON_TYPES: dict[str, str] = {
    **dict(LAKE_PARTS_COLUMNS),
    **dict(QUARANTINE_EVENTS_COLUMNS),
    "run_id": "STRING",
    "total_parts": "BIGINT",
    "defect_count": "BIGINT",
    "defect_rate": "DOUBLE",
    "window_start_ts": "DOUBLE",
    "window_end_ts": "DOUBLE",
    "incomplete_parts": "BIGINT",
    "partial_window_parts": "BIGINT",
    "part_count": "BIGINT",
    **{f"{ch}_mean": "DOUBLE" for ch in CHANNELS},
    **{f"{ch}_std": "DOUBLE" for ch in CHANNELS},
    **{f"{ch}_min": "DOUBLE" for ch in CHANNELS},
    **{f"{ch}_max": "DOUBLE" for ch in CHANNELS},
    **{f"{ch}_missing_parts": "BIGINT" for ch in CHANNELS},
}

_INFLIGHT_INSPECT_COLS = frozenset(
    {
        "image_key",
        "defect_score",
        "predicted_label",
        "model_version",
        "inspection_ts",
        "inspection_ingest_ts",
    }
)
_INFLIGHT_PASSTHROUGH_COLS = frozenset(
    {"part_id", "batch_id", "ts_enter", "m1_ingest_ts", "parts_since_maintenance"}
)


def arrow_schema_from_columns(
    columns: tuple[tuple[str, str], ...],
) -> pa.Schema:
    return pa.schema([(name, _ATHENA_TO_ARROW[dtype]) for name, dtype in columns])


def _build_completed_parts_sql() -> str:
    cols = ",\n    ".join(["run_id", *(name for name, _ in LAKE_PARTS_COLUMNS)])
    return (
        f"SELECT\n    {cols}\nFROM lake_parts\n"
        "WHERE run_id = :run_id\n  AND ts_exit <= :as_of\n"
        "  AND m1_ingest_ts <= :as_of\n  AND inspection_ingest_ts <= :as_of\n"
        "ORDER BY ts_enter ASC, part_id ASC"
    )


def _build_inflight_parts_sql() -> str:
    exprs = ["run_id"]
    for col, _ in LAKE_PARTS_COLUMNS:
        if col in _INFLIGHT_PASSTHROUGH_COLS:
            exprs.append(col)
        elif col in _INFLIGHT_INSPECT_COLS:
            exprs.append(
                f"CASE WHEN ts_exit <= :as_of AND inspection_ingest_ts <= :as_of THEN {col} ELSE NULL END AS {col}"
            )
        else:
            exprs.append(f"CASE WHEN ts_exit <= :as_of THEN {col} ELSE NULL END AS {col}")
    return (
        "SELECT\n    "
        + ",\n    ".join(exprs)
        + "\nFROM lake_parts\nWHERE run_id = :run_id\n  AND ts_enter <= :as_of\n"
        "  AND m1_ingest_ts <= :as_of\n  AND (ts_exit > :as_of OR inspection_ingest_ts > :as_of)\n"
        "ORDER BY ts_enter ASC, part_id ASC"
    )


# Canonical REV-02 parameterized as_of SQL queries (all include WHERE run_id = :run_id)
SQL_COMPLETED_PARTS = _build_completed_parts_sql()
SQL_INFLIGHT_PARTS = _build_inflight_parts_sql()

SQL_QUARANTINE_EVENTS = """
SELECT
    run_id,
    event_type,
    reason_code,
    part_id,
    station_id,
    channel,
    seq,
    event_ts,
    ingest_ts,
    payload_json
FROM quarantine_events
WHERE run_id = :run_id
  AND event_ts <= :as_of
  AND ingest_ts <= :as_of
ORDER BY event_ts ASC, ingest_ts ASC
""".strip()

SQL_BATCH_SUMMARY = """
SELECT
    batch_id,
    COUNT(*) AS total_parts,
    SUM(CASE WHEN predicted_label = 'def_front' THEN 1 ELSE 0 END) AS defect_count,
    AVG(CASE WHEN predicted_label = 'def_front' THEN 1.0 ELSE 0.0 END) AS defect_rate,
    MIN(ts_enter) AS window_start_ts,
    MAX(ts_exit) AS window_end_ts,
    SUM(CASE WHEN complete = FALSE THEN 1 ELSE 0 END) AS incomplete_parts,
    SUM(CASE WHEN partial_window = TRUE THEN 1 ELSE 0 END) AS partial_window_parts
FROM lake_parts
WHERE run_id = :run_id
  AND ts_exit <= :as_of
  AND m1_ingest_ts <= :as_of
  AND inspection_ingest_ts <= :as_of
GROUP BY batch_id
ORDER BY MIN(ts_enter) ASC, batch_id ASC
""".strip()

SQL_SENSOR_SUMMARIES = """
SELECT
    batch_id,
    COUNT(*) AS part_count,
    AVG(spindle_temp_mean) AS spindle_temp_mean,
    STDDEV_SAMP(spindle_temp_mean) AS spindle_temp_std,
    MIN(spindle_temp_mean) AS spindle_temp_min,
    MAX(spindle_temp_max) AS spindle_temp_max,
    SUM(CASE WHEN spindle_temp_count = 0 OR spindle_temp_mean IS NULL THEN 1 ELSE 0 END) AS spindle_temp_missing_parts,
    AVG(feed_rate_mean) AS feed_rate_mean,
    STDDEV_SAMP(feed_rate_mean) AS feed_rate_std,
    MIN(feed_rate_mean) AS feed_rate_min,
    MAX(feed_rate_max) AS feed_rate_max,
    SUM(CASE WHEN feed_rate_count = 0 OR feed_rate_mean IS NULL THEN 1 ELSE 0 END) AS feed_rate_missing_parts,
    AVG(vibration_mean) AS vibration_mean,
    STDDEV_SAMP(vibration_mean) AS vibration_std,
    MIN(vibration_mean) AS vibration_min,
    MAX(vibration_max) AS vibration_max,
    SUM(CASE WHEN vibration_count = 0 OR vibration_mean IS NULL THEN 1 ELSE 0 END) AS vibration_missing_parts
FROM lake_parts
WHERE run_id = :run_id
  AND ts_exit <= :as_of
  AND m1_ingest_ts <= :as_of
  AND inspection_ingest_ts <= :as_of
GROUP BY batch_id
ORDER BY batch_id ASC
""".strip()


@dataclass(frozen=True)
class QueryResult:
    """Structured result returned by both AthenaBackend and LocalDuckDBBackend."""

    dataframe: pd.DataFrame
    rows: list[dict[str, Any]]
    execution_time_ms: float
    sql: str
    data_scanned_bytes: int = 0
    query_execution_id: str | None = None
    backend: str = "sqlite"


class LakehouseBackend(Protocol):
    """Protocol shared by AthenaBackend and LocalDuckDBBackend."""

    def query_completed_parts(self, run_id: str, as_of: float) -> QueryResult: ...
    def query_inflight_parts(self, run_id: str, as_of: float) -> QueryResult: ...
    def query_quarantine_events(self, run_id: str, as_of: float) -> QueryResult: ...
    def query_batch_summary(self, run_id: str, as_of: float) -> QueryResult: ...
    def query_sensor_summaries(self, run_id: str, as_of: float) -> QueryResult: ...


def validate_run_id(run_id: str) -> str:
    if not run_id or not _SAFE_RUN_ID_RE.match(run_id):
        raise ValueError(f"Invalid run_id {run_id!r}; must match {_SAFE_RUN_ID_RE.pattern}")
    return run_id


def validate_as_of(as_of: float) -> float:
    val = float(as_of)
    if not math.isfinite(val):
        raise ValueError(f"Invalid as_of timestamp: {as_of!r}")
    return val


def lake_parts_ddl(bucket: str, glue_db: str) -> str:
    """Athena DDL for lake_parts with Partition Projection on run_id (no Crawlers)."""
    col_defs = ",\n    ".join(f"{name} {dtype}" for name, dtype in LAKE_PARTS_COLUMNS)
    return (
        f"CREATE EXTERNAL TABLE IF NOT EXISTS {glue_db}.lake_parts (\n"
        f"    {col_defs}\n"
        f")\n"
        f"PARTITIONED BY (run_id STRING)\n"
        f"STORED AS PARQUET\n"
        f"LOCATION 's3://{bucket}/lake/'\n"
        f"TBLPROPERTIES (\n"
        f"    'classification' = 'parquet',\n"
        f"    'parquet.compression' = 'SNAPPY',\n"
        f"    'projection.enabled' = 'true',\n"
        f"    'projection.run_id.type' = 'injected',\n"
        f"    'storage.location.template' = 's3://{bucket}/lake/run_id=${{run_id}}/'\n"
        f")"
    )


def quarantine_events_ddl(bucket: str, glue_db: str) -> str:
    """Athena DDL for quarantine_events with Partition Projection on run_id."""
    col_defs = ",\n    ".join(f"{name} {dtype}" for name, dtype in QUARANTINE_EVENTS_COLUMNS)
    return (
        f"CREATE EXTERNAL TABLE IF NOT EXISTS {glue_db}.quarantine_events (\n"
        f"    {col_defs}\n"
        f")\n"
        f"PARTITIONED BY (run_id STRING)\n"
        f"STORED AS PARQUET\n"
        f"LOCATION 's3://{bucket}/quarantine/'\n"
        f"TBLPROPERTIES (\n"
        f"    'classification' = 'parquet',\n"
        f"    'parquet.compression' = 'SNAPPY',\n"
        f"    'projection.enabled' = 'true',\n"
        f"    'projection.run_id.type' = 'injected',\n"
        f"    'storage.location.template' = 's3://{bucket}/quarantine/run_id=${{run_id}}/'\n"
        f")"
    )


def _bind_named_to_positional(sql: str, params: dict[str, Any]) -> tuple[str, list[Any]]:
    ordered_values: list[Any] = []

    def _repl(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in params:
            raise KeyError(f"Missing SQL parameter: {key}")
        ordered_values.append(params[key])
        return "?"

    positional_sql = _NAMED_PARAM_RE.sub(_repl, sql)
    return positional_sql, ordered_values


def _render_athena_sql(sql: str, run_id: str, as_of: float) -> str:
    safe_run_id = validate_run_id(run_id)
    safe_as_of = validate_as_of(as_of)

    def _repl(match: re.Match[str]) -> str:
        key = match.group(1)
        if key == "run_id":
            return f"'{safe_run_id}'"
        if key == "as_of":
            return f"CAST({safe_as_of:.6f} AS DOUBLE)"
        raise KeyError(f"Unexpected Athena SQL parameter: {key}")

    return _NAMED_PARAM_RE.sub(_repl, sql)


def _cast_athena_cell(col_name: str, raw_val: str | None) -> Any:
    if raw_val is None:
        return None
    col_type = _COLUMN_PYTHON_TYPES.get(col_name, "STRING")
    if col_type == "DOUBLE":
        return float(raw_val)
    if col_type == "BIGINT":
        return int(float(raw_val))
    if col_type == "BOOLEAN":
        return str(raw_val).strip().lower() in {"true", "1", "t", "yes"}
    return str(raw_val)


def _df_to_clean_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for row in df.to_dict(orient="records"):
        clean: dict[str, Any] = {}
        for k, v in row.items():
            if v is None or (isinstance(v, float) and math.isnan(v)) or pd.isna(v):
                clean[k] = None
            elif hasattr(v, "item"):
                clean[k] = v.item()
            else:
                clean[k] = v
        records.append(clean)
    return records


def _empty_arrow_table(columns: tuple[tuple[str, str], ...], include_run_id: bool = True) -> pa.Table:
    fields = [pa.field(name, _ATHENA_TO_ARROW[dtype]) for name, dtype in columns]
    if include_run_id:
        fields.append(pa.field("run_id", pa.string()))
    return pa.table({f.name: pa.array([], type=f.type) for f in fields})


class AthenaBackend:
    """Amazon Athena backend using the 1 GB-enforced workgroup and timing metrics."""

    def __init__(
        self,
        *,
        bucket: str,
        env: str = DEFAULT_ENV,
        region: str = AWS_REGION,
        glue_db: str | None = None,
        workgroup: str | None = None,
        output_location: str | None = None,
        athena_client: Any | None = None,
        poll_interval_sec: float = 0.25,
        timeout_sec: float = 60.0,
    ) -> None:
        self.bucket = bucket
        self.env = env
        self.region = region
        self.glue_db = glue_db or glue_db_name(env)
        self.workgroup = workgroup or athena_workgroup_name(env)
        self.output_location = output_location or f"s3://{bucket}/athena-results/"
        self.client = athena_client or boto3.client("athena", region_name=region)
        self.poll_interval_sec = poll_interval_sec
        self.timeout_sec = timeout_sec

    def ensure_tables(self) -> list[str]:
        """Create lake_parts and quarantine_events Athena tables via DDL (no Crawlers)."""
        execution_ids: list[str] = []
        for ddl in (
            lake_parts_ddl(self.bucket, self.glue_db),
            quarantine_events_ddl(self.bucket, self.glue_db),
        ):
            res = self._execute_raw_sql(ddl, fetch_results=False)
            if res.query_execution_id:
                execution_ids.append(res.query_execution_id)
        return execution_ids

    def _execute_raw_sql(self, sql: str, *, fetch_results: bool = True) -> QueryResult:
        t0 = time.perf_counter()
        start_resp = self.client.start_query_execution(
            QueryString=sql,
            QueryExecutionContext={"Database": self.glue_db},
            ResultConfiguration={"OutputLocation": self.output_location},
            WorkGroup=self.workgroup,
        )
        qid = start_resp["QueryExecutionId"]

        deadline = t0 + self.timeout_sec
        exec_info: dict[str, Any] = {}
        while True:
            desc = self.client.get_query_execution(QueryExecutionId=qid)
            exec_info = desc["QueryExecution"]
            state = exec_info["Status"]["State"]
            if state == "SUCCEEDED":
                break
            if state in {"FAILED", "CANCELLED"}:
                reason = exec_info["Status"].get("StateChangeReason", state)
                raise RuntimeError(f"Athena query {qid} {state}: {reason}")
            if time.perf_counter() > deadline:
                raise TimeoutError(f"Athena query {qid} timed out after {self.timeout_sec}s")
            time.sleep(self.poll_interval_sec)

        stats = exec_info.get("Statistics", {})
        data_scanned = int(stats.get("DataScannedInBytes", 0))
        if data_scanned > ATHENA_SCAN_CUTOFF_BYTES:
            raise RuntimeError(
                f"Athena scan {data_scanned} bytes exceeded {ATHENA_SCAN_CUTOFF_BYTES} byte limit"
            )
        wall_ms = (time.perf_counter() - t0) * 1000.0
        engine_ms = stats.get("EngineExecutionTimeInMillis")
        execution_time_ms = float(engine_ms) if engine_ms is not None else wall_ms

        if not fetch_results:
            return QueryResult(
                dataframe=pd.DataFrame(),
                rows=[],
                execution_time_ms=execution_time_ms,
                sql=sql,
                data_scanned_bytes=data_scanned,
                query_execution_id=qid,
                backend="athena",
            )

        rows_data: list[dict[str, Any]] = []
        headers: list[str] = []
        next_token: str | None = None
        first_page = True
        while True:
            kwargs: dict[str, Any] = {"QueryExecutionId": qid}
            if next_token:
                kwargs["NextToken"] = next_token
            page = self.client.get_query_results(**kwargs)
            result_set = page.get("ResultSet", {})
            raw_rows = result_set.get("Rows", [])
            if first_page and not headers:
                col_meta = result_set.get("ResultSetMetadata", {}).get("ColumnInfo", [])
                if raw_rows:
                    headers = [cell.get("VarCharValue", f"col_{i}") for i, cell in enumerate(raw_rows[0].get("Data", []))]
                    raw_rows = raw_rows[1:]
                elif col_meta:
                    headers = [c.get("Name", f"col_{i}") for i, c in enumerate(col_meta)]
                first_page = False
            for r in raw_rows:
                cells = r.get("Data", [])
                rec: dict[str, Any] = {}
                for idx, col_name in enumerate(headers):
                    val = cells[idx].get("VarCharValue") if idx < len(cells) else None
                    rec[col_name] = _cast_athena_cell(col_name, val)
                rows_data.append(rec)
            next_token = page.get("NextToken")
            if not next_token:
                break

        df = pd.DataFrame(rows_data, columns=headers) if headers else pd.DataFrame()
        return QueryResult(
            dataframe=df,
            rows=rows_data,
            execution_time_ms=execution_time_ms,
            sql=sql,
            data_scanned_bytes=data_scanned,
            query_execution_id=qid,
            backend="athena",
        )

    def _run_as_of_query(self, template: str, run_id: str, as_of: float) -> QueryResult:
        sql = _render_athena_sql(template, run_id, as_of)
        return self._execute_raw_sql(sql, fetch_results=True)

    def query_completed_parts(self, run_id: str, as_of: float) -> QueryResult:
        return self._run_as_of_query(SQL_COMPLETED_PARTS, run_id, as_of)

    def query_inflight_parts(self, run_id: str, as_of: float) -> QueryResult:
        return self._run_as_of_query(SQL_INFLIGHT_PARTS, run_id, as_of)

    def query_quarantine_events(self, run_id: str, as_of: float) -> QueryResult:
        return self._run_as_of_query(SQL_QUARANTINE_EVENTS, run_id, as_of)

    def query_batch_summary(self, run_id: str, as_of: float) -> QueryResult:
        return self._run_as_of_query(SQL_BATCH_SUMMARY, run_id, as_of)

    def query_sensor_summaries(self, run_id: str, as_of: float) -> QueryResult:
        return self._run_as_of_query(SQL_SENSOR_SUMMARIES, run_id, as_of)


def ensure_lakehouse_tables(
    *,
    bucket: str,
    env: str = DEFAULT_ENV,
    region: str = AWS_REGION,
    athena_client: Any | None = None,
) -> list[str]:
    """Convenience helper to create Athena tables with Partition Projection."""
    backend = AthenaBackend(bucket=bucket, env=env, region=region, athena_client=athena_client)
    return backend.ensure_tables()


class _SqliteStddevSamp:
    """Sample standard deviation (ddof=1) aggregate for SQLite fallback."""

    def __init__(self) -> None:
        self.values: list[float] = []

    def step(self, value: Any) -> None:
        if value is not None:
            fval = float(value)
            if math.isfinite(fval):
                self.values.append(fval)

    def finalize(self) -> float | None:
        n = len(self.values)
        if n < 2:
            return None
        mean = sum(self.values) / n
        var = sum((x - mean) ** 2 for x in self.values) / (n - 1)
        return math.sqrt(var)


def _discover_hive_parquet_files(base_dir: Path) -> list[tuple[str, Path]]:
    """Find run_id=<id>/*.parquet partitions under base_dir."""
    if not base_dir.exists():
        return []
    return [
        (p.parent.name[len("run_id="):], p)
        for p in sorted(base_dir.glob("run_id=*/*.parquet"))
        if p.parent.name.startswith("run_id=")
    ]


def _load_hive_table_df(base_dir: Path, columns: tuple[tuple[str, str], ...]) -> pd.DataFrame:
    """Load Hive-partitioned Parquet directory into a DataFrame with run_id column."""
    files = _discover_hive_parquet_files(base_dir)
    if not files:
        return _empty_arrow_table(columns, include_run_id=True).to_pandas()
    frames = []
    for run_id, parquet_path in files:
        df = pq.read_table(parquet_path).to_pandas()
        if "run_id" not in df.columns:
            df["run_id"] = run_id
        frames.append(df)
    combined = pd.concat(frames, ignore_index=True)
    for col_name, _ in columns:
        if col_name not in combined.columns:
            combined[col_name] = None
    return combined


class LocalSQLiteBackend:
    """Offline lakehouse backend executing REV-02 as_of SQL over local Hive-partitioned Parquet."""

    def __init__(
        self,
        root_dir: str | Path,
        *,
        lake_subdir: str = "lake",
        quarantine_subdir: str = "quarantine",
    ) -> None:
        self.root_dir = Path(root_dir)
        self.lake_dir = self.root_dir / lake_subdir
        self.quarantine_dir = self.root_dir / quarantine_subdir

    def execute_sql(self, sql: str, run_id: str, as_of: float) -> QueryResult:
        t0 = time.perf_counter()
        con = sqlite3.connect(":memory:")
        con.create_aggregate("STDDEV_SAMP", 1, _SqliteStddevSamp)
        try:
            lake_df = _load_hive_table_df(self.lake_dir, LAKE_PARTS_COLUMNS)
            quar_df = _load_hive_table_df(self.quarantine_dir, QUARANTINE_EVENTS_COLUMNS)
            lake_df.to_sql("lake_parts", con, index=False, if_exists="replace")
            quar_df.to_sql("quarantine_events", con, index=False, if_exists="replace")

            pos_sql, params = _bind_named_to_positional(
                sql, {"run_id": validate_run_id(run_id), "as_of": validate_as_of(as_of)}
            )
            cur = con.execute(pos_sql, params)
            col_names = [desc[0] for desc in (cur.description or [])]
            raw_rows = cur.fetchall()
            rows_dicts: list[dict[str, Any]] = []
            for tup in raw_rows:
                rec: dict[str, Any] = {}
                for idx, cname in enumerate(col_names):
                    val = tup[idx]
                    if val is not None and _COLUMN_PYTHON_TYPES.get(cname) == "BOOLEAN":
                        val = bool(val)
                    rec[cname] = val
                rows_dicts.append(rec)
            df = pd.DataFrame(rows_dicts, columns=col_names)
        finally:
            con.close()
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return QueryResult(
            dataframe=df,
            rows=_df_to_clean_records(df),
            execution_time_ms=elapsed_ms,
            sql=sql,
            backend="sqlite",
        )

    def query_completed_parts(self, run_id: str, as_of: float) -> QueryResult:
        return self.execute_sql(SQL_COMPLETED_PARTS, run_id, as_of)

    def query_inflight_parts(self, run_id: str, as_of: float) -> QueryResult:
        return self.execute_sql(SQL_INFLIGHT_PARTS, run_id, as_of)

    def query_quarantine_events(self, run_id: str, as_of: float) -> QueryResult:
        return self.execute_sql(SQL_QUARANTINE_EVENTS, run_id, as_of)

    def query_batch_summary(self, run_id: str, as_of: float) -> QueryResult:
        return self.execute_sql(SQL_BATCH_SUMMARY, run_id, as_of)

    def query_sensor_summaries(self, run_id: str, as_of: float) -> QueryResult:
        return self.execute_sql(SQL_SENSOR_SUMMARIES, run_id, as_of)


LocalDuckDBBackend = LocalSQLiteBackend
