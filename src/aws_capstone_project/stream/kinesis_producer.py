"""P4 Kinesis Data Streams producer (PutRecords <=500/call, ~750 rec/s, partition key station_id)."""

from __future__ import annotations

import json
import time
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any

import boto3
from botocore.exceptions import ClientError

from aws_capstone_project.config import AWS_REGION

MAX_PUT_RECORDS_BATCH = 500
DEFAULT_RATE_LIMIT_RPS = 750.0


def build_run_end_marker(run_id: str, station_id: str = "M1") -> dict[str, Any]:
    """Create the end-of-run control sentinel for bounded Kinesis consumption."""
    return {
        "event_type": "run_end",
        "run_id": run_id,
        "station_id": station_id,
    }


def _to_kinesis_record(event: Mapping[str, Any]) -> dict[str, Any]:
    station_id = str(event.get("station_id") or "M1")
    payload = json.dumps(dict(event), separators=(",", ":"), sort_keys=True).encode("utf-8")
    return {
        "Data": payload,
        "PartitionKey": station_id,
    }


def produce_events_to_kinesis(
    events: Iterable[Mapping[str, Any]],
    stream_name: str,
    kinesis_client: Any = None,
    region: str = AWS_REGION,
    batch_size: int = MAX_PUT_RECORDS_BATCH,
    rate_limit_rps: float = DEFAULT_RATE_LIMIT_RPS,
    max_retries: int = 5,
    base_backoff_sec: float = 0.05,
    send_run_end: bool = True,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Stream events to Kinesis using PutRecords with batching, rate limiting, and retries."""
    if not 1 <= batch_size <= MAX_PUT_RECORDS_BATCH:
        raise ValueError(f"batch_size must be in [1, {MAX_PUT_RECORDS_BATCH}], got {batch_size}")

    client = kinesis_client or boto3.client("kinesis", region_name=region)
    event_list = [dict(ev) for ev in events]

    inferred_run_id = run_id
    if inferred_run_id is None and event_list:
        inferred_run_id = str(event_list[0].get("run_id", "")) or None

    run_end_sent = False
    if send_run_end and inferred_run_id:
        event_list.append(build_run_end_marker(run_id=inferred_run_id, station_id="M1"))
        run_end_sent = True

    total_sent = 0
    batches = 0
    retries = 0
    start_t = time.monotonic()

    for idx in range(0, len(event_list), batch_size):
        chunk = event_list[idx : idx + batch_size]
        records = [_to_kinesis_record(ev) for ev in chunk]
        batches += 1
        batch_start = time.monotonic()

        pending = records
        attempt = 0
        while pending:
            resp = client.put_records(StreamName=stream_name, Records=pending)
            failed_count = int(resp.get("FailedRecordCount", 0))
            if failed_count == 0:
                total_sent += len(pending)
                pending = []
                break

            resp_entries = resp.get("Records", [])
            next_pending = [
                rec
                for rec, entry in zip(pending, resp_entries, strict=False)
                if "ErrorCode" in entry
            ]
            succeeded_in_try = len(pending) - len(next_pending)
            total_sent += succeeded_in_try

            if not next_pending:
                break

            attempt += 1
            if attempt > max_retries:
                raise RuntimeError(
                    f"Kinesis PutRecords failed {len(next_pending)} records after {max_retries} retries"
                )
            retries += 1
            if rate_limit_rps > 0:
                time.sleep(base_backoff_sec * (2 ** (attempt - 1)))
            pending = next_pending

        if rate_limit_rps > 0 and idx + batch_size < len(event_list):
            target_duration = len(chunk) / rate_limit_rps
            elapsed = time.monotonic() - batch_start
            if elapsed < target_duration:
                time.sleep(target_duration - elapsed)

    total_elapsed = time.monotonic() - start_t
    return {
        "stream_name": stream_name,
        "records_sent": total_sent,
        "batches": batches,
        "retries": retries,
        "run_end_sent": run_end_sent,
        "elapsed_sec": round(total_elapsed, 4),
    }


def write_events_jsonl(events: Iterable[Mapping[str, Any]], path: str | Path) -> Path:
    """Write simulated events to a local JSONL file for offline replay."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(dict(ev), sort_keys=True) for ev in events]
    out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return out_path


def stream_jsonl_to_kinesis(
    jsonl_path: str | Path,
    stream_name: str,
    kinesis_client: Any = None,
    region: str = AWS_REGION,
    rate_limit_rps: float = DEFAULT_RATE_LIMIT_RPS,
    send_run_end: bool = True,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Read events from a JSONL file and stream them to Kinesis."""
    lines = Path(jsonl_path).read_text(encoding="utf-8").splitlines()
    events: list[dict[str, Any]] = [json.loads(line) for line in lines if line.strip()]
    return produce_events_to_kinesis(
        events=events,
        stream_name=stream_name,
        kinesis_client=kinesis_client,
        region=region,
        rate_limit_rps=rate_limit_rps,
        send_run_end=send_run_end,
        run_id=run_id,
    )


def ensure_kinesis_stream(
    stream_name: str,
    shard_count: int = 1,
    kinesis_client: Any = None,
    region: str = AWS_REGION,
    wait_timeout_sec: float = 120.0,
    poll_interval_sec: float = 1.0,
) -> dict[str, Any]:
    """Idempotently create a Kinesis stream and wait until StreamStatus == ACTIVE."""
    if shard_count < 1:
        raise ValueError(f"shard_count must be >= 1, got {shard_count}")
    client = kinesis_client or boto3.client("kinesis", region_name=region)

    created = False
    try:
        desc = client.describe_stream_summary(StreamName=stream_name)
        status = desc["StreamDescriptionSummary"]["StreamStatus"]
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "")
        if code != "ResourceNotFoundException":
            raise
        client.create_stream(StreamName=stream_name, ShardCount=shard_count)
        created = True
        status = "CREATING"

    deadline = time.monotonic() + wait_timeout_sec
    while status not in ("ACTIVE", "UPDATING"):
        if status == "DELETING":
            raise RuntimeError(f"Kinesis stream {stream_name!r} is currently DELETING")
        if time.monotonic() >= deadline:
            raise TimeoutError(f"Kinesis stream {stream_name!r} did not become ACTIVE within {wait_timeout_sec}s")
        time.sleep(poll_interval_sec)
        desc = client.describe_stream_summary(StreamName=stream_name)
        status = desc["StreamDescriptionSummary"]["StreamStatus"]

    return {
        "stream_name": stream_name,
        "status": status,
        "created": created,
        "shard_count": shard_count,
    }


def delete_kinesis_stream(
    stream_name: str,
    kinesis_client: Any = None,
    region: str = AWS_REGION,
) -> dict[str, Any]:
    """Idempotently delete a Kinesis stream (safe if already absent)."""
    client = kinesis_client or boto3.client("kinesis", region_name=region)
    try:
        client.delete_stream(StreamName=stream_name, EnforceConsumerDeletion=True)
        return {"stream_name": stream_name, "deleted": True, "status": "DELETING"}
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "")
        if code == "ResourceNotFoundException":
            return {"stream_name": stream_name, "deleted": False, "status": "NOT_FOUND"}
        raise


__all__ = [
    "DEFAULT_RATE_LIMIT_RPS",
    "MAX_PUT_RECORDS_BATCH",
    "build_run_end_marker",
    "delete_kinesis_stream",
    "ensure_kinesis_stream",
    "produce_events_to_kinesis",
    "stream_jsonl_to_kinesis",
    "write_events_jsonl",
]
