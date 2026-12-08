"""Rate-limited Amazon Kinesis PutRecords producer (Phase P4)."""

from __future__ import annotations

import json
import time
from typing import Any

import boto3

from aws_capstone_project.config import AWS_REGION, KINESIS_MAX_BATCH, KINESIS_TARGET_RPS


def publish_events(
    stream_name: str,
    events: list[dict[str, Any]],
    region: str = AWS_REGION,
    target_rps: int = KINESIS_TARGET_RPS,
    client: Any | None = None,
) -> int:
    """Publish events in <=500-record batches partitioned by station_id."""
    kinesis = client or boto3.client("kinesis", region_name=region)
    sent = 0
    for i in range(0, len(events), KINESIS_MAX_BATCH):
        chunk = events[i : i + KINESIS_MAX_BATCH]
        records = [
            {
                "Data": json.dumps(ev).encode("utf-8"),
                "PartitionKey": str(ev.get("station_id", "M1")),
            }
            for ev in chunk
        ]
        kinesis.put_records(StreamName=stream_name, Records=records)
        sent += len(chunk)
        if target_rps > 0 and i + KINESIS_MAX_BATCH < len(events):
            time.sleep(len(chunk) / float(target_rps))
    return sent
