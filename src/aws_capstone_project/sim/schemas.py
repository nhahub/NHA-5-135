"""REV-01 lightweight dataclass event schemas and per-type deduplication key helpers."""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any, Literal

EventType = Literal["sensor_reading", "part_at_station", "inspection_result"]
ChannelName = Literal["spindle_temp", "feed_rate", "vibration"]
PredictedLabel = Literal["def_front", "ok_front"]

_VALID_CHANNELS = frozenset({"spindle_temp", "feed_rate", "vibration"})
_VALID_LABELS = frozenset({"def_front", "ok_front"})
_SENSOR_FIELDS = frozenset({"run_id", "event_type", "station_id", "channel", "event_ts", "ingest_ts", "value", "seq"})
_PART_FIELDS = frozenset({"run_id", "event_type", "part_id", "station_id", "ts_enter", "ts_exit", "event_ts", "ingest_ts", "batch_id"})
_INSPECT_FIELDS = frozenset({"run_id", "event_type", "part_id", "station_id", "image_key", "defect_score", "predicted_label", "event_ts", "ingest_ts", "model_version"})


def _non_empty_str(val: Any, name: str) -> str:
    if not isinstance(val, str) or not val:
        raise ValueError(f"{name} must be a non-empty string")
    return val


def _finite_float(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be numeric, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return fval


@dataclass(frozen=True, slots=True)
class SensorReading:
    """10 Hz station sensor telemetry reading."""

    run_id: str
    station_id: str
    channel: str
    event_ts: float
    ingest_ts: float
    value: float
    seq: int
    event_type: str = "sensor_reading"

    def __post_init__(self) -> None:
        _non_empty_str(self.run_id, "run_id")
        _non_empty_str(self.station_id, "station_id")
        if self.event_type != "sensor_reading":
            raise ValueError(f"Invalid event_type for SensorReading: {self.event_type!r}")
        if self.channel not in _VALID_CHANNELS:
            raise ValueError(f"Unsupported channel: {self.channel!r}")
        _finite_float(self.event_ts, "event_ts")
        _finite_float(self.ingest_ts, "ingest_ts")
        _finite_float(self.value, "value")
        if isinstance(self.seq, bool) or not isinstance(self.seq, int) or self.seq < 0:
            raise ValueError(f"seq must be >= 0 int, got {self.seq!r}")

    def dedupe_key(self) -> tuple[str, str, str, int]:
        return (self.run_id, self.station_id, self.channel, self.seq)

    def model_dump(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class PartAtStation:
    """Part dwell interval at a manufacturing station."""

    run_id: str
    part_id: str
    station_id: str
    ts_enter: float
    ts_exit: float
    event_ts: float
    ingest_ts: float
    batch_id: str
    event_type: str = "part_at_station"

    def __post_init__(self) -> None:
        _non_empty_str(self.run_id, "run_id")
        _non_empty_str(self.part_id, "part_id")
        _non_empty_str(self.station_id, "station_id")
        _non_empty_str(self.batch_id, "batch_id")
        if self.event_type != "part_at_station":
            raise ValueError(f"Invalid event_type for PartAtStation: {self.event_type!r}")
        ts_en = _finite_float(self.ts_enter, "ts_enter")
        ts_ex = _finite_float(self.ts_exit, "ts_exit")
        ev_ts = _finite_float(self.event_ts, "event_ts")
        _finite_float(self.ingest_ts, "ingest_ts")
        if ts_ex <= ts_en:
            raise ValueError(f"ts_exit ({ts_ex}) must be > ts_enter ({ts_en})")
        if not math.isclose(ev_ts, ts_ex, rel_tol=0.0, abs_tol=1e-9):
            raise ValueError(f"event_ts ({ev_ts}) must equal ts_exit ({ts_ex})")

    def dedupe_key(self) -> tuple[str, str, str]:
        return (self.run_id, self.part_id, self.station_id)

    def model_dump(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class InspectionResult:
    """CAM1 automated vision inspection result for a part."""

    run_id: str
    part_id: str
    image_key: str
    defect_score: float
    predicted_label: str
    event_ts: float
    ingest_ts: float
    model_version: str
    station_id: str = "CAM1"
    event_type: str = "inspection_result"

    def __post_init__(self) -> None:
        _non_empty_str(self.run_id, "run_id")
        _non_empty_str(self.part_id, "part_id")
        _non_empty_str(self.station_id, "station_id")
        _non_empty_str(self.image_key, "image_key")
        _non_empty_str(self.model_version, "model_version")
        if self.event_type != "inspection_result":
            raise ValueError(f"Invalid event_type for InspectionResult: {self.event_type!r}")
        score = _finite_float(self.defect_score, "defect_score")
        if not (0.0 <= score <= 1.0):
            raise ValueError(f"defect_score must be in [0, 1], got {score}")
        if self.predicted_label not in _VALID_LABELS:
            raise ValueError(f"Unsupported predicted_label: {self.predicted_label!r}")
        _finite_float(self.event_ts, "event_ts")
        _finite_float(self.ingest_ts, "ingest_ts")

    def dedupe_key(self) -> tuple[str, str]:
        return (self.run_id, self.part_id)

    def model_dump(self) -> dict[str, Any]:
        return asdict(self)


SimEvent = SensorReading | PartAtStation | InspectionResult


def parse_event(raw: Mapping[str, Any] | SimEvent) -> SimEvent:
    """Validate and parse a raw mapping or dataclass into a strict REV-01 event."""
    if isinstance(raw, (SensorReading, PartAtStation, InspectionResult)):
        return raw
    if not isinstance(raw, Mapping):
        raise TypeError(f"Expected mapping or SimEvent, got {type(raw).__name__}")
    event_type = raw.get("event_type")
    if event_type == "sensor_reading":
        if not set(raw.keys()).issubset(_SENSOR_FIELDS):
            raise ValueError(f"Extra fields in sensor_reading: {set(raw.keys()) - _SENSOR_FIELDS}")
        return SensorReading(
            run_id=raw["run_id"],
            station_id=raw["station_id"],
            channel=raw["channel"],
            event_ts=float(raw["event_ts"]),
            ingest_ts=float(raw["ingest_ts"]),
            value=float(raw["value"]),
            seq=raw["seq"],
        )
    if event_type == "part_at_station":
        if not set(raw.keys()).issubset(_PART_FIELDS):
            raise ValueError(f"Extra fields in part_at_station: {set(raw.keys()) - _PART_FIELDS}")
        return PartAtStation(
            run_id=raw["run_id"],
            part_id=raw["part_id"],
            station_id=raw["station_id"],
            ts_enter=float(raw["ts_enter"]),
            ts_exit=float(raw["ts_exit"]),
            event_ts=float(raw["event_ts"]),
            ingest_ts=float(raw["ingest_ts"]),
            batch_id=raw["batch_id"],
        )
    if event_type == "inspection_result":
        if not set(raw.keys()).issubset(_INSPECT_FIELDS):
            raise ValueError(f"Extra fields in inspection_result: {set(raw.keys()) - _INSPECT_FIELDS}")
        return InspectionResult(
            run_id=raw["run_id"],
            part_id=raw["part_id"],
            station_id=raw.get("station_id", "CAM1"),
            image_key=raw["image_key"],
            defect_score=float(raw["defect_score"]),
            predicted_label=raw["predicted_label"],
            event_ts=float(raw["event_ts"]),
            ingest_ts=float(raw["ingest_ts"]),
            model_version=raw["model_version"],
        )
    raise ValueError(f"Unsupported event_type: {event_type!r}")


def get_dedupe_key(event: Mapping[str, Any] | SimEvent) -> tuple[Any, ...]:
    """Return the REV-01 per-type deduplication key for a validated or raw event."""
    return parse_event(event).dedupe_key()


__all__ = [
    "ChannelName",
    "EventType",
    "InspectionResult",
    "PartAtStation",
    "PredictedLabel",
    "SensorReading",
    "SimEvent",
    "get_dedupe_key",
    "parse_event",
]
