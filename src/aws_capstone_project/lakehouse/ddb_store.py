"""DynamoDB and in-memory state store with REV-02 SK as_of queries and PROPOSED-only requests."""

from __future__ import annotations

import hashlib
from decimal import Decimal
from typing import Any, Protocol

import boto3
from boto3.dynamodb.conditions import Key

from aws_capstone_project.config import AWS_REGION, DEFAULT_ENV, ddb_table_name, format_utc_iso


def _to_ddb_value(value: Any) -> Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, dict):
        return {k: _to_ddb_value(v) for k, v in value.items() if v is not None}
    if isinstance(value, (list, tuple)):
        return [_to_ddb_value(v) for v in value]
    return value


def _from_ddb_value(value: Any) -> Any:
    if isinstance(value, Decimal):
        if value == int(value):
            return int(value)
        return float(value)
    if isinstance(value, dict):
        return {k: _from_ddb_value(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_from_ddb_value(v) for v in value]
    return value


def _deterministic_req_id(
    run_id: str,
    as_of: float,
    target_batch_or_channel: str,
    hypothesis: str,
    proposed_experiment: str,
) -> str:
    digest = hashlib.sha256(
        f"{run_id}|{as_of:.6f}|{target_batch_or_channel}|{hypothesis}|{proposed_experiment}".encode(
            "utf-8"
        )
    ).hexdigest()
    return f"req-{digest[:12]}"


class StateStore(Protocol):
    """Protocol shared by DynamoDBStateStore and InMemoryStateStore."""

    def write_snapshot(
        self,
        run_id: str,
        effective_ts: float,
        active_batch: str,
        parts_since_maintenance: int,
        maintenance_event: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...

    def get_state_as_of(self, run_id: str, as_of: float) -> dict[str, Any] | None: ...

    def list_snapshots_as_of(self, run_id: str, as_of: float) -> list[dict[str, Any]]: ...

    def propose_evidence_request(
        self,
        *,
        run_id: str,
        as_of: float,
        hypothesis: str,
        proposed_experiment: str,
        target_batch_or_channel: str,
        rationale: str,
        evidence_ids: list[str],
        req_id: str | None = None,
        status: str | None = None,
    ) -> dict[str, Any]: ...

    def list_proposed_requests(self, run_id: str) -> list[dict[str, Any]]: ...


def _build_snapshot_item(
    run_id: str,
    effective_ts: float,
    active_batch: str,
    parts_since_maintenance: int,
    maintenance_event: dict[str, Any] | None = None,
) -> dict[str, Any]:
    ts_val = float(effective_ts)
    iso_ts = format_utc_iso(ts_val)
    item: dict[str, Any] = {
        "PK": run_id,
        "SK": f"SNAP#{iso_ts}",
        "record_type": "SNAPSHOT",
        "run_id": run_id,
        "effective_ts": ts_val,
        "effective_ts_iso": iso_ts,
        "active_batch": active_batch,
        "parts_since_maintenance": int(parts_since_maintenance),
    }
    if maintenance_event is not None:
        item["maintenance_event"] = dict(maintenance_event)
    return item


def _build_request_item(
    *,
    run_id: str,
    as_of: float,
    hypothesis: str,
    proposed_experiment: str,
    target_batch_or_channel: str,
    rationale: str,
    evidence_ids: list[str],
    req_id: str | None = None,
) -> dict[str, Any]:
    as_of_val = float(as_of)
    as_of_iso = format_utc_iso(as_of_val)
    resolved_req_id = req_id or _deterministic_req_id(
        run_id, as_of_val, target_batch_or_channel, hypothesis, proposed_experiment
    )
    return {
        "PK": run_id,
        "SK": f"REQ#{as_of_iso}#{resolved_req_id}",
        "record_type": "EVIDENCE_REQUEST",
        "run_id": run_id,
        "req_id": resolved_req_id,
        "as_of": as_of_val,
        "as_of_iso": as_of_iso,
        "status": "PROPOSED",  # D-12 hardcoded server-side
        "hypothesis": hypothesis,
        "proposed_experiment": proposed_experiment,
        "target_batch_or_channel": target_batch_or_channel,
        "rationale": rationale,
        "evidence_ids": list(evidence_ids),
    }


class DynamoDBStateStore:
    """DynamoDB-backed state snapshot and PROPOSED-only evidence request store."""

    def __init__(
        self,
        *,
        table_name: str | None = None,
        env: str = DEFAULT_ENV,
        region: str = AWS_REGION,
        ddb_resource: Any | None = None,
    ) -> None:
        self.table_name = table_name or ddb_table_name(env)
        self.region = region
        self._ddb = ddb_resource or boto3.resource("dynamodb", region_name=region)
        self.table = self._ddb.Table(self.table_name)

    def write_snapshot(
        self,
        run_id: str,
        effective_ts: float,
        active_batch: str,
        parts_since_maintenance: int,
        maintenance_event: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        item = _build_snapshot_item(
            run_id, effective_ts, active_batch, parts_since_maintenance, maintenance_event
        )
        self.table.put_item(Item=_to_ddb_value(item))
        return item

    def get_state_as_of(self, run_id: str, as_of: float) -> dict[str, Any] | None:
        as_of_iso = format_utc_iso(float(as_of))
        resp = self.table.query(
            KeyConditionExpression=Key("PK").eq(run_id)
            & Key("SK").between("SNAP#", f"SNAP#{as_of_iso}"),
            ScanIndexForward=False,
            Limit=1,
        )
        items = resp.get("Items", [])
        if not items:
            return None
        return _from_ddb_value(items[0])

    def list_snapshots_as_of(self, run_id: str, as_of: float) -> list[dict[str, Any]]:
        as_of_iso = format_utc_iso(float(as_of))
        items: list[dict[str, Any]] = []
        last_key: dict[str, Any] | None = None
        while True:
            kwargs: dict[str, Any] = {
                "KeyConditionExpression": Key("PK").eq(run_id)
                & Key("SK").between("SNAP#", f"SNAP#{as_of_iso}"),
                "ScanIndexForward": True,
            }
            if last_key:
                kwargs["ExclusiveStartKey"] = last_key
            resp = self.table.query(**kwargs)
            items.extend(_from_ddb_value(item) for item in resp.get("Items", []))
            last_key = resp.get("LastEvaluatedKey")
            if not last_key:
                break
        return items

    def propose_evidence_request(
        self,
        *,
        run_id: str,
        as_of: float,
        hypothesis: str,
        proposed_experiment: str,
        target_batch_or_channel: str,
        rationale: str,
        evidence_ids: list[str],
        req_id: str | None = None,
        status: str | None = None,  # ignored: server-hardcoded PROPOSED (D-12)
    ) -> dict[str, Any]:
        del status
        item = _build_request_item(
            run_id=run_id,
            as_of=as_of,
            hypothesis=hypothesis,
            proposed_experiment=proposed_experiment,
            target_batch_or_channel=target_batch_or_channel,
            rationale=rationale,
            evidence_ids=evidence_ids,
            req_id=req_id,
        )
        self.table.put_item(Item=_to_ddb_value(item))
        return item

    def list_proposed_requests(self, run_id: str) -> list[dict[str, Any]]:
        items: list[dict[str, Any]] = []
        last_key: dict[str, Any] | None = None
        while True:
            kwargs: dict[str, Any] = {
                "KeyConditionExpression": Key("PK").eq(run_id) & Key("SK").begins_with("REQ#"),
                "ScanIndexForward": True,
            }
            if last_key:
                kwargs["ExclusiveStartKey"] = last_key
            resp = self.table.query(**kwargs)
            items.extend(_from_ddb_value(item) for item in resp.get("Items", []))
            last_key = resp.get("LastEvaluatedKey")
            if not last_key:
                break
        return items


class InMemoryStateStore:
    """Offline DynamoDB-compatible store enforcing identical SK range & PROPOSED rules."""

    def __init__(self) -> None:
        self._items: dict[tuple[str, str], dict[str, Any]] = {}

    def write_snapshot(
        self,
        run_id: str,
        effective_ts: float,
        active_batch: str,
        parts_since_maintenance: int,
        maintenance_event: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        item = _build_snapshot_item(
            run_id, effective_ts, active_batch, parts_since_maintenance, maintenance_event
        )
        self._items[(run_id, item["SK"])] = item
        return dict(item)

    def get_state_as_of(self, run_id: str, as_of: float) -> dict[str, Any] | None:
        matches = self.list_snapshots_as_of(run_id, as_of)
        if not matches:
            return None
        return dict(matches[-1])

    def list_snapshots_as_of(self, run_id: str, as_of: float) -> list[dict[str, Any]]:
        upper = f"SNAP#{format_utc_iso(float(as_of))}"
        matched = [
            dict(item)
            for (pk, sk), item in self._items.items()
            if pk == run_id and "SNAP#" <= sk <= upper
        ]
        matched.sort(key=lambda r: r["SK"])
        return matched

    def propose_evidence_request(
        self,
        *,
        run_id: str,
        as_of: float,
        hypothesis: str,
        proposed_experiment: str,
        target_batch_or_channel: str,
        rationale: str,
        evidence_ids: list[str],
        req_id: str | None = None,
        status: str | None = None,  # ignored: server-hardcoded PROPOSED (D-12)
    ) -> dict[str, Any]:
        del status
        item = _build_request_item(
            run_id=run_id,
            as_of=as_of,
            hypothesis=hypothesis,
            proposed_experiment=proposed_experiment,
            target_batch_or_channel=target_batch_or_channel,
            rationale=rationale,
            evidence_ids=evidence_ids,
            req_id=req_id,
        )
        self._items[(run_id, item["SK"])] = item
        return dict(item)

    def list_proposed_requests(self, run_id: str) -> list[dict[str, Any]]:
        matched = [
            dict(item)
            for (pk, sk), item in self._items.items()
            if pk == run_id and sk.startswith("REQ#")
        ]
        matched.sort(key=lambda r: r["SK"])
        return matched
