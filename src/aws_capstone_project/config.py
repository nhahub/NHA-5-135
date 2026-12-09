"""Centralized immutable configuration, naming helpers, and constants."""

from __future__ import annotations

import math
import os
from dataclasses import dataclass
from datetime import datetime, timezone

AWS_REGION = "us-east-1"
DEFAULT_ENV = "dev"

S3_PREFIXES: tuple[str, ...] = (
    "raw/",
    "images/",
    "models/",
    "lake/",
    "quarantine/",
    "docs/",
    "athena-results/",
)
SCRATCH_LIFECYCLE_PREFIXES: tuple[str, ...] = ("athena-results/", "raw/scratch/")
SCRATCH_LIFECYCLE_DAYS = 7

ATHENA_SCAN_CUTOFF_BYTES = 1_073_741_824  # 1 GB
ATHENA_LATENCY_TARGET_MS = 3500.0

BUDGET_AMOUNT_USD = 40.0
BUDGET_NOTIFICATION_THRESHOLDS: tuple[float, ...] = (50.0, 75.0, 90.0, 100.0)
MAX_SPEND_USD = 50.0

SAGEMAKER_DLC_ACCOUNT_ID = "763104351884"
SAGEMAKER_PYTORCH_CPU_IMAGE_URI = os.environ.get(
    "RCIA_SAGEMAKER_IMAGE_URI",
    "763104351884.dkr.ecr.us-east-1.amazonaws.com/"
    "pytorch-inference:2.5.1-cpu-py311-ubuntu22.04-sagemaker",
)

DEFAULT_BEDROCK_MODEL = "us.amazon.nova-pro-v1:0"
SECONDARY_BEDROCK_MODEL = "us.amazon.nova-2-lite-v1:0"
SONNET_BEDROCK_MODEL = SECONDARY_BEDROCK_MODEL

DEV_SEEDS: dict[str, list[int]] = {
    "S1": [101, 102, 103],
    "S8": [201, 202, 203],
}
EVAL_SEEDS: dict[str, list[int]] = {
    "S1": [11, 22, 33, 44, 55],
    "S8": [66, 77, 99, 111, 133],
}
DEMO_S8_SEED = 77

PARTS_PER_RUN = 1000
SAMPLE_HZ = 10
M1_DWELL_SEC = 2.0
IDLE_GAP_SEC = 0.5
LATE_WATERMARK_SEC = 10.0

CHANNELS: tuple[str, ...] = ("spindle_temp", "feed_rate", "vibration")
FAULT_RATES: dict[str, float] = {
    "dupe": 0.01,
    "late": 0.01,
    "missing": 0.005,
}

SIM_NOMINAL_PARAMS: dict[str, tuple[float, float]] = {
    "spindle_temp": (65.0, 1.2),
    "feed_rate": (120.0, 2.5),
    "vibration": (0.45, 0.05),
}

SCENARIO_DEFECT_PROBS: dict[str, dict[str, float]] = {
    "S1": {"Batch_A": 0.10, "Batch_B": 0.18},
    "S8": {"Batch_A": 0.10},
}

# Frozen Bernoulli CUSUM constants (S8-dev calibrated for < 2% FPR)
CUSUM_P0 = 0.10
CUSUM_P1 = 0.18
CUSUM_K = math.log((1.0 - CUSUM_P0) / (1.0 - CUSUM_P1)) / math.log(
    (CUSUM_P1 * (1.0 - CUSUM_P0)) / (CUSUM_P0 * (1.0 - CUSUM_P1))
)
CUSUM_H = 11.0


@dataclass(frozen=True)
class CusumParams:
    """Immutable Bernoulli CUSUM parameters supporting attribute and key lookup."""

    p0: float
    p1: float
    k: float
    h: float

    def __getitem__(self, item: str) -> float:
        if item in {"p0", "p1", "k", "h"}:
            return float(getattr(self, item))
        raise KeyError(item)

    def to_dict(self) -> dict[str, float]:
        return {"p0": self.p0, "p1": self.p1, "k": self.k, "h": self.h}


CUSUM_FROZEN = CusumParams(p0=CUSUM_P0, p1=CUSUM_P1, k=CUSUM_K, h=CUSUM_H)


def bucket_name(env: str, account_id: str) -> str:
    return f"rcia-{env}-{account_id}-data"


def ddb_table_name(env: str) -> str:
    return f"rcia-{env}-state"


def glue_db_name(env: str) -> str:
    return f"rcia_{env}_db"


def athena_workgroup_name(env: str) -> str:
    return f"rcia-{env}-wg"


def budget_name(env: str) -> str:
    return f"rcia-{env}-monthly-cap"


def sagemaker_role_name(env: str) -> str:
    return f"rcia-{env}-sagemaker-exec-role"


def kinesis_stream_name(env: str) -> str:
    return f"rcia-{env}-events"


def get_sagemaker_image_uri(override: str | None = None) -> str:
    if override:
        return override
    return os.environ.get("RCIA_SAGEMAKER_IMAGE_URI", SAGEMAKER_PYTORCH_CPU_IMAGE_URI)


def format_utc_iso(ts: float) -> str:
    """Convert epoch seconds to fixed-width ISO-8601 UTC YYYY-MM-DDTHH:MM:SS.ffffffZ."""
    dt = datetime.fromtimestamp(float(ts), tz=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def parse_utc_iso(iso_str: str) -> float:
    """Parse ISO-8601 UTC string back to epoch seconds."""
    normalized = iso_str.replace("Z", "+00:00")
    return datetime.fromisoformat(normalized).timestamp()
