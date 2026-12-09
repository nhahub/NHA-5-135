"""P2 manufacturing simulator, schemas, prediction cache, maintenance manual, and oracle."""

from aws_capstone_project.sim.manual_doc import (
    MANUAL_S3_KEY,
    generate_manual_markdown,
    upload_manual_to_s3,
    write_manual_local,
)
from aws_capstone_project.sim.oracle import (
    ChannelOracleStats,
    PartOracleRecord,
    evaluate_linkage,
    read_manifest_jsonl,
    write_manifest_jsonl,
)
from aws_capstone_project.sim.prediction_cache import CachedPrediction, PredictionCache
from aws_capstone_project.sim.schemas import (
    InspectionResult,
    PartAtStation,
    SensorReading,
    get_dedupe_key,
    parse_event,
)
from aws_capstone_project.sim.simulator import (
    SimulationResult,
    build_event_stream,
    simulate_run,
)

__all__ = [
    "CachedPrediction",
    "ChannelOracleStats",
    "InspectionResult",
    "MANUAL_S3_KEY",
    "PartAtStation",
    "PartOracleRecord",
    "PredictionCache",
    "SensorReading",
    "SimulationResult",
    "build_event_stream",
    "evaluate_linkage",
    "generate_manual_markdown",
    "get_dedupe_key",
    "parse_event",
    "read_manifest_jsonl",
    "simulate_run",
    "upload_manual_to_s3",
    "write_manifest_jsonl",
    "write_manual_local",
]
