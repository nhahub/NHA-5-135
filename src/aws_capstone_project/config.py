"""Central configuration constants for the DEPI AWS Final Project."""

from __future__ import annotations

AWS_REGION = "us-east-1"
S3_PREFIXES = (
    "raw/",
    "images/",
    "models/",
    "lake/",
    "quarantine/",
    "docs/",
    "athena-results/",
)
SCRATCH_LIFECYCLE_PREFIXES = ("raw/", "athena-results/")
SCRATCH_EXPIRATION_DAYS = 7

ATHENA_WORKGROUP = "rcia-workgroup"
ATHENA_DATABASE = "rcia_lakehouse"
ATHENA_BYTES_SCAN_LIMIT = 1_073_741_824  # 1 GB

DDB_TABLE_PREFIX = "rcia-state"
KINESIS_STREAM_PREFIX = "rcia-telemetry"
KINESIS_MAX_BATCH = 500
KINESIS_TARGET_RPS = 750

BEDROCK_MODELS = (
    "us.anthropic.claude-sonnet-4-6",
    "us.anthropic.claude-haiku-4-5-20251001-v1:0",
)

BUDGET_LIMIT_USD = 40.0
BUDGET_THRESHOLDS = (50.0, 75.0, 90.0, 100.0)

# Simulator & Stream Processing Defaults (REV-01, REV-03 Option A)
SENSOR_HZ = 10
M1_DWELL_SECONDS = 2.0
M1_GAP_SECONDS = 0.5
EXPECTED_SAMPLES_PER_PART = int(SENSOR_HZ * M1_DWELL_SECONDS)
SENSOR_CHANNELS = ("spindle_temp", "feed_rate", "vibration")
MAX_LATE_BUFFER_SECONDS = 10.0  # REV-03 Option A
