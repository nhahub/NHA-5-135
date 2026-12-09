"""P7 guarded, Pydantic-validated as_of tools and evidence_id pool."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from pydantic import BaseModel, ConfigDict, Field

from aws_capstone_project.agent.scorer import (
    newcombe_two_proportion_ci,
    score_run,
    wilson_ci,
)
from aws_capstone_project.config import CHANNELS, format_utc_iso
from aws_capstone_project.lakehouse.athena_lakehouse import LakehouseBackend
from aws_capstone_project.lakehouse.ddb_store import StateStore

_DEFAULT_MANUAL_TEXT = """# M1 Machining Center & CAM1 Inspection Maintenance Manual

## SEC-1: Machine Overview & Nominal Operating Envelopes
Station M1 performs CNC impeller machining with ~2.0 s dwell and 0.5 s inter-part idle gap.
Nominal 10 Hz sensor ranges:
- spindle_temp: 65.0 C +/- 1.2 C (alert if sustained > 70.0 C)
- feed_rate: 120.0 mm/min +/- 2.5 mm/min
- vibration: 0.45 g +/- 0.05 g (auxiliary monitoring channel)

## SEC-2: Routine Maintenance & Tool Wear Schedule
Routine preventive maintenance is performed pre-run (before part 1).
parts_since_maintenance increments by 1 per machined part.
Note: Step-wise material batch changes can align temporally with maintenance intervals;
controlled A/B trials are required before attributing defect shifts to tool wear vs. material batch.

## SEC-3: Material Batch Traceability & Incoming Casting Quality
Castings arrive in lot-tracked batches (e.g., Batch_A, Batch_B).
Lot-level metallurgical variance (porosity, surface inclusions) can elevate def_front rates
without shifting M1 spindle temperature, feed rate, or vibration readings.

## SEC-4: CAM1 Vision Inspection & Defect Classification
CAM1 captures 300x300 grayscale images and scores them via ResNet18 (`def_front` vs `ok_front`).
All defect rates in lakehouse summaries reflect classifier `predicted_label` outputs.

## SEC-5: Evidence Request & Change Control Protocol
Suspected root causes require formal evidence requests recorded with status = PROPOSED.
No process change or experiment is considered approved or executed until engineering sign-off.
"""

_SEC_HEADING_RE = re.compile(r"^##\s+(SEC-\d+)\s*:\s*(.+)$", re.MULTILINE)


class DefectRateInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str | None = Field(default=None, description="Run identifier matching active investigation.")
    as_of: float | None = Field(default=None, description="Optional epoch timestamp clamped <= investigation as_of.")


class SensorSummariesInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str | None = Field(default=None, description="Run identifier matching active investigation.")
    as_of: float | None = Field(default=None, description="Optional epoch timestamp clamped <= investigation as_of.")


class MaintenanceHistoryInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str | None = Field(default=None, description="Run identifier matching active investigation.")
    as_of: float | None = Field(default=None, description="Optional epoch timestamp clamped <= investigation as_of.")


class HypothesisScorerInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str | None = Field(default=None, description="Run identifier matching active investigation.")
    as_of: float | None = Field(default=None, description="Optional epoch timestamp clamped <= investigation as_of.")


class ManualLookupInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    section_id: str | None = Field(default=None, description="Manual section ID such as SEC-1..SEC-5 or 'all'.")
    query: str | None = Field(default=None, description="Optional keyword filter within manual sections.")


class ProposeEvidenceRequestInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    hypothesis: str = Field(..., min_length=3, description="Hypothesis requiring controlled verification.")
    proposed_experiment: str = Field(..., min_length=3, description="Controlled experiment or validation plan.")
    target_batch_or_channel: str = Field(..., min_length=1, description="Target batch, channel, or maintenance factor.")
    rationale: str = Field(..., min_length=3, description="Evidence-backed rationale.")
    evidence_ids: list[str] = Field(..., min_length=1, description="Supporting evidence_ids from tool outputs.")


@dataclass
class ToolContext:
    """Session context enforcing as_of bounds and tracking verified evidence_ids."""

    run_id: str
    as_of: float
    lakehouse_backend: LakehouseBackend
    state_backend: StateStore
    manual_text: str | None = None
    manual_path: Path | None = None
    manual_s3_bucket: str | None = None
    manual_s3_key: str = "docs/m1_maintenance_manual.md"
    s3_client: Any | None = None
    evidence_pool: dict[str, dict[str, Any]] = field(default_factory=dict)
    last_scorer_result: dict[str, Any] | None = None
    proposed_requests: list[dict[str, Any]] = field(default_factory=list)

    def resolve_run_id(self, requested_run_id: str | None) -> str:
        if requested_run_id is not None and requested_run_id != self.run_id:
            raise ValueError(
                f"run_id mismatch: requested {requested_run_id!r}, expected {self.run_id!r}"
            )
        return self.run_id

    def clamp_as_of(self, requested_as_of: float | None) -> float:
        if requested_as_of is None:
            return float(self.as_of)
        return min(float(requested_as_of), float(self.as_of))

    def register_evidence(
        self,
        evidence_id: str,
        *,
        tool_name: str,
        summary: str,
        data: dict[str, Any],
        as_of: float | None = None,
    ) -> str:
        effective_as_of = float(self.as_of if as_of is None else as_of)
        self.evidence_pool[evidence_id] = {
            "evidence_id": evidence_id,
            "tool": tool_name,
            "run_id": self.run_id,
            "as_of": effective_as_of,
            "as_of_iso": format_utc_iso(effective_as_of),
            "summary": summary,
            "data": data,
        }
        return evidence_id

    def load_manual_text(self) -> str:
        if self.manual_text:
            return self.manual_text
        if self.manual_path is not None and Path(self.manual_path).exists():
            self.manual_text = Path(self.manual_path).read_text(encoding="utf-8")
            return self.manual_text
        if self.manual_s3_bucket and self.s3_client is not None:
            try:
                obj = self.s3_client.get_object(
                    Bucket=self.manual_s3_bucket, Key=self.manual_s3_key
                )
                self.manual_text = obj["Body"].read().decode("utf-8")
                return self.manual_text
            except Exception:
                pass
        self.manual_text = _DEFAULT_MANUAL_TEXT
        return self.manual_text


def defect_rate_by_batch_and_window(
    ctx: ToolContext, raw_input: dict[str, Any] | DefectRateInput | None = None
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, DefectRateInput)
        else DefectRateInput.model_validate(raw_input or {})
    )
    run_id = ctx.resolve_run_id(params.run_id)
    effective_as_of = ctx.clamp_as_of(params.as_of)

    batch_res = ctx.lakehouse_backend.query_batch_summary(run_id, effective_as_of)
    inflight_res = ctx.lakehouse_backend.query_inflight_parts(run_id, effective_as_of)
    quar_res = ctx.lakehouse_backend.query_quarantine_events(run_id, effective_as_of)

    batches_out: list[dict[str, Any]] = []
    total_parts = 0
    total_defects = 0
    for row in batch_res.rows:
        b_id = str(row["batch_id"])
        n = int(row["total_parts"] or 0)
        d = int(row["defect_count"] or 0)
        rate = float(d / n) if n > 0 else 0.0
        w_low, w_high = wilson_ci(d, n)
        total_parts += n
        total_defects += d
        ev_id = f"EV-BATCH-{b_id}"
        entry = {
            "evidence_id": ev_id,
            "batch_id": b_id,
            "total_parts": n,
            "defect_count": d,
            "defect_rate": rate,
            "wilson_ci_95": [w_low, w_high],
            "window_start_ts": row.get("window_start_ts"),
            "window_end_ts": row.get("window_end_ts"),
            "incomplete_parts": int(row.get("incomplete_parts") or 0),
            "partial_window_parts": int(row.get("partial_window_parts") or 0),
        }
        ctx.register_evidence(
            ev_id,
            tool_name="defect_rate_by_batch_and_window",
            summary=f"{b_id}: {d}/{n} defects ({rate:.1%})",
            data=entry,
            as_of=effective_as_of,
        )
        batches_out.append(entry)

    newcombe_ci = None
    if len(batches_out) >= 2:
        b0, b1 = batches_out[0], batches_out[1]
        newcombe_ci = newcombe_two_proportion_ci(
            b0["defect_count"], b0["total_parts"], b1["defect_count"], b1["total_parts"]
        )

    overall_rate = float(total_defects / total_parts) if total_parts > 0 else 0.0
    summary_ev = "EV-BATCH-SUMMARY"
    payload = {
        "evidence_id": summary_ev,
        "run_id": run_id,
        "as_of": effective_as_of,
        "as_of_iso": format_utc_iso(effective_as_of),
        "total_completed_parts": total_parts,
        "total_defects": total_defects,
        "overall_defect_rate": overall_rate,
        "inflight_or_uninspected_parts": len(inflight_res.rows),
        "quarantined_events_as_of": len(quar_res.rows),
        "batches": batches_out,
        "newcombe_ci": newcombe_ci,
        "query_execution_time_ms": batch_res.execution_time_ms,
    }
    ctx.register_evidence(
        summary_ev,
        tool_name="defect_rate_by_batch_and_window",
        summary=f"Overall completed {total_defects}/{total_parts} ({overall_rate:.1%}) as_of {format_utc_iso(effective_as_of)}",
        data=payload,
        as_of=effective_as_of,
    )
    return payload


def sensor_summaries(
    ctx: ToolContext, raw_input: dict[str, Any] | SensorSummariesInput | None = None
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, SensorSummariesInput)
        else SensorSummariesInput.model_validate(raw_input or {})
    )
    run_id = ctx.resolve_run_id(params.run_id)
    effective_as_of = ctx.clamp_as_of(params.as_of)

    sensor_res = ctx.lakehouse_backend.query_sensor_summaries(run_id, effective_as_of)
    batches_out: list[dict[str, Any]] = []
    for row in sensor_res.rows:
        b_id = str(row["batch_id"])
        ev_id = f"EV-SENSOR-{b_id}"
        channels_data: dict[str, dict[str, Any]] = {}
        for ch in CHANNELS:
            channels_data[ch] = {
                "mean": row.get(f"{ch}_mean"),
                "std": row.get(f"{ch}_std"),
                "min": row.get(f"{ch}_min"),
                "max": row.get(f"{ch}_max"),
                "missing_parts": int(row.get(f"{ch}_missing_parts") or 0),
            }
        entry = {
            "evidence_id": ev_id,
            "batch_id": b_id,
            "part_count": int(row.get("part_count") or 0),
            "channels": channels_data,
        }
        ctx.register_evidence(
            ev_id,
            tool_name="sensor_summaries",
            summary=f"M1 sensor stats for {b_id} ({entry['part_count']} parts)",
            data=entry,
            as_of=effective_as_of,
        )
        batches_out.append(entry)

    summary_ev = "EV-SENSOR-SUMMARY"
    payload = {
        "evidence_id": summary_ev,
        "run_id": run_id,
        "as_of": effective_as_of,
        "as_of_iso": format_utc_iso(effective_as_of),
        "batches": batches_out,
        "query_execution_time_ms": sensor_res.execution_time_ms,
    }
    ctx.register_evidence(
        summary_ev,
        tool_name="sensor_summaries",
        summary=f"M1 sensor summaries across {len(batches_out)} batch(es) as_of {format_utc_iso(effective_as_of)}",
        data=payload,
        as_of=effective_as_of,
    )
    return payload


def maintenance_history(
    ctx: ToolContext, raw_input: dict[str, Any] | MaintenanceHistoryInput | None = None
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, MaintenanceHistoryInput)
        else MaintenanceHistoryInput.model_validate(raw_input or {})
    )
    run_id = ctx.resolve_run_id(params.run_id)
    effective_as_of = ctx.clamp_as_of(params.as_of)

    snapshots = ctx.state_backend.list_snapshots_as_of(run_id, effective_as_of)
    latest_state = ctx.state_backend.get_state_as_of(run_id, effective_as_of)
    completed_res = ctx.lakehouse_backend.query_completed_parts(run_id, effective_as_of)
    df = completed_res.dataframe

    psm_min = None
    psm_max = None
    if not df.empty and "parts_since_maintenance" in df.columns:
        valid_psm = df["parts_since_maintenance"].dropna()
        if not valid_psm.empty:
            psm_min = int(valid_psm.min())
            psm_max = int(valid_psm.max())

    maint_events = [
        snap["maintenance_event"]
        for snap in snapshots
        if snap.get("maintenance_event") is not None
    ]

    ev_id = "EV-MAINT-HISTORY"
    payload = {
        "evidence_id": ev_id,
        "run_id": run_id,
        "as_of": effective_as_of,
        "as_of_iso": format_utc_iso(effective_as_of),
        "latest_state": latest_state,
        "snapshots_count": len(snapshots),
        "snapshots": snapshots,
        "maintenance_events": maint_events,
        "parts_since_maintenance_range": [psm_min, psm_max],
        "confounding_note": (
            "parts_since_maintenance increases monotonically from pre-run maintenance and can "
            "correlate strongly with mid-run batch transitions (HYPOTHESIS-NEEDS-EXPERIMENT)."
        ),
    }
    ctx.register_evidence(
        ev_id,
        tool_name="maintenance_history",
        summary=f"Maintenance & state snapshots as_of {format_utc_iso(effective_as_of)} (snapshots={len(snapshots)})",
        data=payload,
        as_of=effective_as_of,
    )
    return payload


def hypothesis_scorer(
    ctx: ToolContext, raw_input: dict[str, Any] | HypothesisScorerInput | None = None
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, HypothesisScorerInput)
        else HypothesisScorerInput.model_validate(raw_input or {})
    )
    run_id = ctx.resolve_run_id(params.run_id)
    effective_as_of = ctx.clamp_as_of(params.as_of)

    completed_res = ctx.lakehouse_backend.query_completed_parts(run_id, effective_as_of)
    scored = score_run(completed_res.dataframe)
    ctx.last_scorer_result = scored

    primary_ev = "EV-SCORER-PRIMARY"
    cusum_ev = "EV-SCORER-CUSUM"
    conf_ev = "EV-SCORER-CONFOUNDING"

    ctx.register_evidence(
        primary_ev,
        tool_name="hypothesis_scorer",
        summary=f"Clustered LogReg status={scored['status']}, top={scored['top_ranked_factor']}",
        data=scored,
        as_of=effective_as_of,
    )
    ctx.register_evidence(
        cusum_ev,
        tool_name="hypothesis_scorer",
        summary=f"Bernoulli CUSUM alarm={scored['cusum']['alarm_triggered']}, max={scored['cusum']['max_cusum']:.2f}/h={scored['cusum']['h']}",
        data=scored["cusum"],
        as_of=effective_as_of,
    )
    ctx.register_evidence(
        conf_ev,
        tool_name="hypothesis_scorer",
        summary=scored["confounding_caveat"]["message"],
        data=scored["confounding_caveat"],
        as_of=effective_as_of,
    )

    return {
        "evidence_id": primary_ev,
        "cusum_evidence_id": cusum_ev,
        "confounding_evidence_id": conf_ev,
        "run_id": run_id,
        "as_of": effective_as_of,
        "as_of_iso": format_utc_iso(effective_as_of),
        **scored,
    }


def _parse_manual_sections(text: str) -> list[dict[str, str]]:
    matches = list(_SEC_HEADING_RE.finditer(text))
    if not matches:
        return [{"section_id": "SEC-1", "title": "Manual", "content": text.strip()}]
    sections: list[dict[str, str]] = []
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections.append(
            {
                "section_id": match.group(1).strip(),
                "title": match.group(2).strip(),
                "content": text[start:end].strip(),
            }
        )
    return sections


def manual_lookup(
    ctx: ToolContext, raw_input: dict[str, Any] | ManualLookupInput | None = None
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, ManualLookupInput)
        else ManualLookupInput.model_validate(raw_input or {})
    )
    sections = _parse_manual_sections(ctx.load_manual_text())

    matched = sections
    if params.section_id and params.section_id.lower() != "all":
        target = params.section_id.strip().upper()
        matched = [s for s in matched if s["section_id"].upper() == target]
    if params.query:
        q = params.query.strip().lower()
        matched = [
            s
            for s in matched
            if q in s["title"].lower() or q in s["content"].lower() or q in s["section_id"].lower()
        ]

    returned_sections: list[dict[str, str]] = []
    for sec in matched:
        ev_id = f"EV-MANUAL-{sec['section_id']}"
        entry = {"evidence_id": ev_id, **sec}
        ctx.register_evidence(
            ev_id,
            tool_name="manual_lookup",
            summary=f"{sec['section_id']}: {sec['title']}",
            data=entry,
        )
        returned_sections.append(entry)

    agg_ev = "EV-MANUAL-LOOKUP"
    payload = {
        "evidence_id": agg_ev,
        "matched_count": len(returned_sections),
        "sections": returned_sections,
    }
    ctx.register_evidence(
        agg_ev,
        tool_name="manual_lookup",
        summary=f"Manual lookup matched {len(returned_sections)} section(s)",
        data=payload,
    )
    return payload


def propose_evidence_request(
    ctx: ToolContext, raw_input: dict[str, Any] | ProposeEvidenceRequestInput
) -> dict[str, Any]:
    params = (
        raw_input
        if isinstance(raw_input, ProposeEvidenceRequestInput)
        else ProposeEvidenceRequestInput.model_validate(raw_input)
    )
    record = ctx.state_backend.propose_evidence_request(
        run_id=ctx.run_id,
        as_of=ctx.as_of,
        hypothesis=params.hypothesis,
        proposed_experiment=params.proposed_experiment,
        target_batch_or_channel=params.target_batch_or_channel,
        rationale=params.rationale,
        evidence_ids=params.evidence_ids,
        status="PROPOSED",  # D-12 server-hardcoded
    )
    # Enforce server-side invariant even if a custom store was injected
    record["status"] = "PROPOSED"
    ev_id = f"EV-REQ-{record['req_id']}"
    ctx.register_evidence(
        ev_id,
        tool_name="propose_evidence_request",
        summary=f"PROPOSED evidence request {record['req_id']} for {params.target_batch_or_channel}",
        data=record,
    )
    ctx.proposed_requests.append(record)
    return {"evidence_id": ev_id, **record}


_TOOL_REGISTRY: dict[str, tuple[type[BaseModel], Callable[[ToolContext, Any], dict[str, Any]], str]] = {
    "defect_rate_by_batch_and_window": (
        DefectRateInput,
        defect_rate_by_batch_and_window,
        "Compute as_of-filtered defect rates by batch and time window with Wilson/Newcombe CIs.",
    ),
    "sensor_summaries": (
        SensorSummariesInput,
        sensor_summaries,
        "Compute as_of-filtered M1 sensor channel summaries (spindle_temp, feed_rate, vibration) by batch.",
    ),
    "maintenance_history": (
        MaintenanceHistoryInput,
        maintenance_history,
        "Fetch as_of-filtered DynamoDB state snapshots, maintenance events, and parts_since_maintenance range.",
    ),
    "hypothesis_scorer": (
        HypothesisScorerInput,
        hypothesis_scorer,
        "Run deterministic image_key-clustered LogReg (Bonferroni k=3) and S8-calibrated Bernoulli CUSUM.",
    ),
    "manual_lookup": (
        ManualLookupInput,
        manual_lookup,
        "Look up sections (SEC-1..SEC-5) in the M1/CAM1 maintenance manual.",
    ),
    "propose_evidence_request": (
        ProposeEvidenceRequestInput,
        propose_evidence_request,
        "Record a follow-up controlled experiment proposal in DynamoDB with status hardcoded to PROPOSED.",
    ),
}


def _clean_json_schema(schema: dict[str, Any]) -> dict[str, Any]:
    cleaned: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "additionalProperties": False,
    }
    for prop_name, prop_schema in schema.get("properties", {}).items():
        prop_clean: dict[str, Any] = {}
        if "anyOf" in prop_schema:
            non_null = [opt for opt in prop_schema["anyOf"] if opt.get("type") != "null"]
            if non_null:
                prop_clean.update(non_null[0])
        else:
            for k in ("type", "items", "description", "minLength"):
                if k in prop_schema:
                    prop_clean[k] = prop_schema[k]
        if "description" in prop_schema and "description" not in prop_clean:
            prop_clean["description"] = prop_schema["description"]
        cleaned["properties"][prop_name] = prop_clean
    if "required" in schema:
        cleaned["required"] = schema["required"]
    return cleaned


def get_bedrock_tool_config() -> dict[str, Any]:
    """Build Bedrock Converse toolConfig from the 6 Pydantic tool schemas."""
    tools = []
    for tool_name, (model_cls, _, desc) in _TOOL_REGISTRY.items():
        tools.append(
            {
                "toolSpec": {
                    "name": tool_name,
                    "description": desc,
                    "inputSchema": {"json": _clean_json_schema(model_cls.model_json_schema())},
                }
            }
        )
    return {"tools": tools}


def dispatch_tool(
    tool_name: str, raw_input: dict[str, Any] | None, ctx: ToolContext
) -> dict[str, Any]:
    """Validate tool input via Pydantic and execute the corresponding as_of-enforced tool."""
    if tool_name not in _TOOL_REGISTRY:
        raise ValueError(f"Unknown tool: {tool_name!r}")
    model_cls, fn, _ = _TOOL_REGISTRY[tool_name]
    validated = model_cls.model_validate(raw_input or {})
    return fn(ctx, validated)
