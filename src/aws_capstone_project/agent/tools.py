"""Pydantic-validated, as_of-filtered tools for the Bedrock agent (REV-02)."""

from __future__ import annotations

from typing import Any, Literal

import pandas as pd
from pydantic import BaseModel, ConfigDict, Field

from aws_capstone_project.agent.scorer import score_hypotheses
from aws_capstone_project.config import SENSOR_CHANNELS
from aws_capstone_project.lakehouse.dynamodb_state import write_proposed_evidence_request
from aws_capstone_project.sim.manual_doc import MAINTENANCE_MANUAL_SECTIONS


class RunAsOfInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    run_id: str = Field(min_length=1, max_length=128)
    as_of: float = Field(gt=0)


class ManualLookupInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    section: Literal[
        "M1_MACHINING",
        "MATERIAL_BATCHES",
        "ROUTINE_MAINTENANCE",
        "CAM1_INSPECTION",
    ]


class ProposeEvidenceInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    run_id: str = Field(min_length=1, max_length=128)
    hypothesis: str = Field(min_length=5, max_length=300)
    rationale: str = Field(min_length=5, max_length=600)
    evidence_ids: list[str] = Field(min_length=1)


def filter_df_as_of(df: pd.DataFrame, run_id: str, as_of: float) -> pd.DataFrame:
    """Apply REV-02 temporal filter: ts_enter <= as_of AND ingest_ts <= as_of; null ts_exit > as_of."""
    sub = df[(df["run_id"] == run_id) & (df["ts_enter"] <= as_of) & (df["ingest_ts"] <= as_of)].copy()
    if "ts_exit" in sub.columns:
        sub.loc[sub["ts_exit"] > as_of, "ts_exit"] = None
    return sub


class GuardedToolset:
    """Stateful execution wrapper over as_of-filtered Parquet, snapshots, and DDB."""

    def __init__(
        self,
        lake_df: pd.DataFrame,
        maintenance_events: list[dict[str, Any]],
        ddb_snapshots: list[dict[str, Any]] | None = None,
        ddb_table: Any | None = None,
    ) -> None:
        self.lake_df = lake_df
        self.maintenance_events = maintenance_events
        self.ddb_snapshots = ddb_snapshots or []
        self.ddb_table = ddb_table
        self.evidence_pool: set[str] = set()

    def _register_ev(self, eid: str) -> str:
        self.evidence_pool.add(eid)
        return eid

    def dispatch(self, tool_name: str, raw_input: dict[str, Any]) -> dict[str, Any]:
        """Validate toolUse.input via Pydantic and execute deterministic tool logic."""
        if tool_name == "defect_rate_by_batch_and_window":
            inp = RunAsOfInput.model_validate(raw_input)
            sub = filter_df_as_of(self.lake_df, inp.run_id, inp.as_of)
            rows = []
            for batch_id, grp in sub.groupby("batch_id", sort=True):
                eid = self._register_ev(f"EV-BATCH-{inp.run_id}-{batch_id}")
                rows.append(
                    {
                        "evidence_id": eid,
                        "batch_id": str(batch_id),
                        "n_parts": int(len(grp)),
                        "n_defects": int(grp["defect"].sum()),
                        "defect_rate": round(float(grp["defect"].mean()), 4),
                    }
                )
            active_snaps = [
                s
                for s in self.ddb_snapshots
                if s.get("run_id") == inp.run_id and float(s.get("effective_ts", 0.0)) <= inp.as_of
            ]
            active_batch = (
                max(active_snaps, key=lambda s: float(s["effective_ts"]))["batch_id"]
                if active_snaps
                else None
            )
            return {"batches": rows, "active_batch_as_of": active_batch}

        if tool_name == "sensor_summaries":
            inp = RunAsOfInput.model_validate(raw_input)
            sub = filter_df_as_of(self.lake_df, inp.run_id, inp.as_of)
            summaries = []
            for ch in SENSOR_CHANNELS:
                vals = sub[f"{ch}_mean"].dropna()
                eid = self._register_ev(f"EV-SENSOR-{inp.run_id}-{ch}")
                summaries.append(
                    {
                        "evidence_id": eid,
                        "channel": ch,
                        "mean": round(float(vals.mean()), 4) if len(vals) else None,
                        "std": round(float(vals.std(ddof=1)), 4) if len(vals) > 1 else None,
                        "missing_windows": int(sub[f"{ch}_mean"].isna().sum()),
                    }
                )
            return {"sensors": summaries}

        if tool_name == "maintenance_history":
            inp = RunAsOfInput.model_validate(raw_input)
            events = [
                {
                    "evidence_id": self._register_ev(f"EV-MAINT-{inp.run_id}-{i}"),
                    **ev,
                }
                for i, ev in enumerate(self.maintenance_events, start=1)
                if ev["run_id"] == inp.run_id
                and float(ev["event_ts"]) <= inp.as_of
                and float(ev["ingest_ts"]) <= inp.as_of
            ]
            return {"maintenance_events": events}

        if tool_name == "hypothesis_scorer":
            inp = RunAsOfInput.model_validate(raw_input)
            sub = filter_df_as_of(self.lake_df, inp.run_id, inp.as_of)
            result = score_hypotheses(sub)
            eid = self._register_ev(f"EV-SCORE-{inp.run_id}")
            result["evidence_id"] = eid
            return result

        if tool_name == "manual_lookup":
            inp = ManualLookupInput.model_validate(raw_input)
            eid = self._register_ev(f"EV-MANUAL-{inp.section}")
            return {
                "evidence_id": eid,
                "section": inp.section,
                "content": MAINTENANCE_MANUAL_SECTIONS[inp.section],
            }

        if tool_name == "propose_evidence_request":
            inp = ProposeEvidenceInput.model_validate(raw_input)
            item = write_proposed_evidence_request(
                self.ddb_table,
                run_id=inp.run_id,
                hypothesis=inp.hypothesis,
                rationale=inp.rationale,
                evidence_ids=inp.evidence_ids,
            )
            return {"evidence_request": item}

        raise ValueError(f"Unknown tool: {tool_name}")
