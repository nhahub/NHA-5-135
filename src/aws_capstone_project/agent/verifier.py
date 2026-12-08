"""Evidence ID Verifier and Typed Claim Validator for agent reports (P7)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

ClaimType = Literal["OBSERVED", "INFERRED", "HYPOTHESIS-NEEDS-EXPERIMENT"]


class TypedClaim(BaseModel):
    model_config = ConfigDict(extra="forbid")
    statement: str = Field(min_length=5)
    claim_type: ClaimType
    evidence_ids: list[str] = Field(min_length=1)


class InvestigationReport(BaseModel):
    model_config = ConfigDict(extra="forbid")
    run_id: str
    as_of: float
    summary: str
    primary_finding: str
    claims: list[TypedClaim] = Field(min_length=1)


def verify_report(report: InvestigationReport, evidence_pool: set[str]) -> list[str]:
    """Return list of verification errors; empty list means report passed all guards."""
    errors: list[str] = []
    for idx, claim in enumerate(report.claims):
        for eid in claim.evidence_ids:
            if eid not in evidence_pool:
                errors.append(f"Claim {idx} cites unknown or out-of-window evidence_id '{eid}'")
        stmt_lower = claim.statement.lower()
        if claim.claim_type == "OBSERVED" and ("cause" in stmt_lower or "caused" in stmt_lower):
            errors.append(f"Claim {idx} marks causation as OBSERVED instead of INFERRED/HYPOTHESIS")
        if "experiment confirmed" in stmt_lower or "experiment completed" in stmt_lower:
            errors.append(f"Claim {idx} falsely implies an experiment was executed")
    return errors
