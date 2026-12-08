"""Append-only DynamoDB timestamped snapshots and PROPOSED-only evidence requests."""

from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from typing import Any


def _to_ddb_item(raw: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in raw.items():
        if isinstance(v, float):
            out[k] = Decimal(str(v))
        else:
            out[k] = v
    return out


def write_state_snapshots(ddb_table: Any, snapshots: list[dict[str, Any]]) -> int:
    """Write append-only timestamped snapshots (SK = effective_ts) to DynamoDB."""
    for snap in snapshots:
        ddb_table.put_item(Item=_to_ddb_item(snap))
    return len(snapshots)


def query_active_batch_as_of(
    ddb_table: Any,
    run_id: str,
    as_of: float,
) -> str | None:
    """Query latest snapshot with SK <= as_of (REV-02)."""
    from boto3.dynamodb.conditions import Key

    resp = ddb_table.query(
        KeyConditionExpression=Key("PK").eq(f"RUN#{run_id}#BATCH")
        & Key("SK").lte(f"{as_of:.3f}"),
        ScanIndexForward=False,
        Limit=1,
    )
    items = resp.get("Items", [])
    return str(items[0]["batch_id"]) if items else None


def write_proposed_evidence_request(
    ddb_table: Any | None,
    run_id: str,
    hypothesis: str,
    rationale: str,
    evidence_ids: list[str],
) -> dict[str, Any]:
    """Persist evidence request with server-hardcoded status='PROPOSED' (D-12)."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    item = {
        "PK": f"RUN#{run_id}#EVIDENCE_REQ",
        "SK": now,
        "run_id": run_id,
        "hypothesis": hypothesis,
        "rationale": rationale,
        "evidence_ids": evidence_ids,
        "status": "PROPOSED",  # Hardcoded server-side (D-12)
        "created_at": now,
    }
    if ddb_table is not None:
        ddb_table.put_item(Item=item)
    return item
