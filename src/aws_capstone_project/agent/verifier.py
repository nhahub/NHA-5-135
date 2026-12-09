"""P7 Evidence ID Verifier and Typed Claim Validator."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from aws_capstone_project.config import format_utc_iso

VALID_CLAIM_TYPES = (
    "OBSERVED",
    "INFERRED",
    "HYPOTHESIS-NEEDS-EXPERIMENT",
)

_CAUSAL_PREDICATE_RE = re.compile(
    r"\b(cause[sd]?|causal|root\s+cause|driven\s+by|due\s+to|because\s+of|"
    r"blam(?:e|ed|es|ing)|attributable\s+to|proves?|proved|proven)\b",
    re.IGNORECASE,
)
_BATCH_OR_MAINT_RE = re.compile(
    r"\b(batch|batch_a|batch_b|material_batch|maintenance|parts_since_maintenance)\b",
    re.IGNORECASE,
)
_EXPERIMENT_EXECUTED_RE = re.compile(
    r"(?<!no\s)(?<!not\s)\b("
    r"experiment\s+(?:(?:was|has\s+been|had\s+been)\s+(?:already\s+)?|already\s+)(?:executed|run|ran|completed|performed|approved)|"
    r"(?:we|agent|system)\s+(?:executed|ran|completed|performed)\s+(?:the|an?)\s+experiment|"
    r"confirmed\s+experimentally|"
    r"status\s*[:=]\s*['\"]?(?:approved|executed|completed)['\"]?"
    r")\b",
    re.IGNORECASE,
)


class TypedClaim(BaseModel):
    model_config = ConfigDict(extra="forbid")

    claim_id: str = Field(..., min_length=1)
    claim_type: Literal["OBSERVED", "INFERRED", "HYPOTHESIS-NEEDS-EXPERIMENT"]
    statement: str = Field(..., min_length=3)
    evidence_ids: list[str] = Field(default_factory=list)


class InvestigationReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str = Field(..., min_length=1)
    as_of: float
    as_of_iso: str | None = None
    status: Literal["cause_ranked", "normal_variation", "inconclusive"]
    top_ranked_factor: str = Field(..., min_length=1)
    summary: str = Field(..., min_length=3)
    claims: list[TypedClaim] = Field(default_factory=list)
    ranked_hypotheses: list[dict[str, Any]] = Field(default_factory=list)
    proposed_evidence_requests: list[dict[str, Any]] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _populate_as_of_iso(self) -> InvestigationReport:
        if not self.as_of_iso:
            self.as_of_iso = format_utc_iso(float(self.as_of))
        return self


@dataclass(frozen=True)
class VerificationResult:
    passed: bool
    errors: list[str]
    checked_claims: int
    checked_evidence_ids: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "errors": list(self.errors),
            "checked_claims": self.checked_claims,
            "checked_evidence_ids": self.checked_evidence_ids,
        }


def verify_evidence_ids(
    report: InvestigationReport | dict[str, Any],
    evidence_pool: dict[str, Any],
) -> tuple[list[str], int]:
    """Ensure >=1 evidence_id per claim and 100% cited IDs exist in evidence_pool."""
    rep = report if isinstance(report, InvestigationReport) else InvestigationReport.model_validate(report)
    errors: list[str] = []
    checked_ids = 0

    if not rep.claims:
        errors.append("Report must contain at least 1 typed claim.")
        return errors, checked_ids

    for claim in rep.claims:
        if not claim.evidence_ids:
            errors.append(f"Claim {claim.claim_id!r} cites zero evidence_ids (minimum 1 required).")
            continue
        for ev_id in claim.evidence_ids:
            checked_ids += 1
            if ev_id not in evidence_pool:
                errors.append(
                    f"Claim {claim.claim_id!r} cites unknown or out-of-window evidence_id {ev_id!r}."
                )

    for idx, req in enumerate(rep.proposed_evidence_requests):
        req_ev_ids = req.get("evidence_ids") or []
        for ev_id in req_ev_ids:
            checked_ids += 1
            if ev_id not in evidence_pool:
                errors.append(
                    f"Proposed evidence request [{idx}] cites unknown evidence_id {ev_id!r}."
                )

    return errors, checked_ids


def verify_typed_claims(
    report: InvestigationReport | dict[str, Any],
    *,
    scorer_result: dict[str, Any] | None = None,
) -> list[str]:
    """Enforce OBSERVED / INFERRED / HYPOTHESIS-NEEDS-EXPERIMENT honesty invariants."""
    rep = report if isinstance(report, InvestigationReport) else InvestigationReport.model_validate(report)
    errors: list[str] = []

    if _EXPERIMENT_EXECUTED_RE.search(rep.summary):
        errors.append("Report summary illegally claims an experiment was already executed or approved.")

    has_hypothesis_experiment = False
    for claim in rep.claims:
        if claim.claim_type not in VALID_CLAIM_TYPES:
            errors.append(f"Claim {claim.claim_id!r} has invalid claim_type {claim.claim_type!r}.")

        if claim.claim_type == "HYPOTHESIS-NEEDS-EXPERIMENT":
            has_hypothesis_experiment = True

        if claim.claim_type == "OBSERVED":
            if _CAUSAL_PREDICATE_RE.search(claim.statement) and _BATCH_OR_MAINT_RE.search(
                claim.statement
            ):
                errors.append(
                    f"Claim {claim.claim_id!r} makes a causal claim blaming batch/maintenance "
                    "with claim_type='OBSERVED'; use 'INFERRED' or 'HYPOTHESIS-NEEDS-EXPERIMENT'."
                )

        if _EXPERIMENT_EXECUTED_RE.search(claim.statement):
            errors.append(
                f"Claim {claim.claim_id!r} illegally claims an experiment was already executed or approved."
            )

    if rep.status == "cause_ranked" and not has_hypothesis_experiment:
        errors.append(
            "Reports with status='cause_ranked' must include at least one "
            "'HYPOTHESIS-NEEDS-EXPERIMENT' claim (including parts_since_maintenance confounding)."
        )

    for idx, req in enumerate(rep.proposed_evidence_requests):
        req_status = str(req.get("status", ""))
        if req_status != "PROPOSED":
            errors.append(
                f"Proposed evidence request [{idx}] has status={req_status!r}; must be 'PROPOSED' (D-12)."
            )

    if scorer_result is not None:
        expected_status = scorer_result.get("status")
        if expected_status and rep.status != expected_status:
            errors.append(
                f"Report status={rep.status!r} contradicts deterministic scorer status={expected_status!r}."
            )

    return errors


def verify_report(
    report: InvestigationReport | dict[str, Any],
    evidence_pool: dict[str, Any],
    *,
    scorer_result: dict[str, Any] | None = None,
) -> VerificationResult:
    """Run both Evidence ID Verifier and Typed Claim Validator."""
    rep = report if isinstance(report, InvestigationReport) else InvestigationReport.model_validate(report)
    ev_errors, checked_ids = verify_evidence_ids(rep, evidence_pool)
    claim_errors = verify_typed_claims(rep, scorer_result=scorer_result)
    all_errors = [*ev_errors, *claim_errors]
    return VerificationResult(
        passed=(len(all_errors) == 0),
        errors=all_errors,
        checked_claims=len(rep.claims),
        checked_evidence_ids=checked_ids,
    )
