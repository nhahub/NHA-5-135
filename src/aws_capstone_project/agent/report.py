"""Fixed-section JSON and Obsidian-compatible Markdown report renderer."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from aws_capstone_project.agent.verifier import InvestigationReport, VerificationResult


def _to_report_dict(
    report: InvestigationReport | dict[str, Any],
    verification: VerificationResult | None = None,
) -> dict[str, Any]:
    rep = (
        report
        if isinstance(report, InvestigationReport)
        else InvestigationReport.model_validate(report)
    )
    payload: dict[str, Any] = {
        "run_id": rep.run_id,
        "as_of": float(rep.as_of),
        "as_of_iso": rep.as_of_iso,
        "status": rep.status,
        "top_ranked_factor": rep.top_ranked_factor,
        "summary": rep.summary,
        "claims": [c.model_dump() for c in rep.claims],
        "ranked_hypotheses": list(rep.ranked_hypotheses),
        "proposed_evidence_requests": list(rep.proposed_evidence_requests),
        "limitations": list(rep.limitations),
    }
    if verification is not None:
        payload["verification"] = verification.to_dict()
    return payload


def render_report_json(
    report: InvestigationReport | dict[str, Any],
    verification: VerificationResult | None = None,
) -> str:
    """Render deterministic fixed-section JSON string."""
    payload = _to_report_dict(report, verification=verification)
    return json.dumps(payload, indent=2, sort_keys=False)


def render_report_markdown(
    report: InvestigationReport | dict[str, Any],
    verification: VerificationResult | None = None,
) -> str:
    """Render Obsidian-compatible Markdown with YAML frontmatter, wikilinks, and callouts."""
    data = _to_report_dict(report, verification=verification)
    lines: list[str] = [
        "---",
        f'title: "Investigation Report — {data["run_id"]}"',
        "type: investigation-report",
        f'run_id: "{data["run_id"]}"',
        f'as_of: {data["as_of"]}',
        f'as_of_iso: "{data["as_of_iso"]}"',
        f'status: "{data["status"]}"',
        f'top_ranked_factor: "{data["top_ranked_factor"]}"',
        "tags:",
        "  - investigation",
        "  - causal-evidence",
        "  - bedrock-agent",
        "---",
        "",
        f"# Investigation Report — `{data['run_id']}`",
        "",
        "**Architecture Hub:** [[0- DEPI - Capstone AWS Machine Learning Project]] · "
        "**Engineering Spec:** [[TECHNICAL_SPEC]] · "
        "**C4 Overview:** [[docs/architecture/c4/architecture-overview]]",
        "",
        "> [!info] Temporal Boundary & Status",
        f"> - **Run ID:** `{data['run_id']}`",
        f"> - **as_of Boundary:** `{data['as_of_iso']}` (`{data['as_of']}`)",
        f"> - **Scorer Status:** `{data['status']}`",
        f"> - **Top Ranked Factor:** `{data['top_ranked_factor']}`",
        "",
        "## 1. Executive Summary",
        "",
        data["summary"],
        "",
        "## 2. Typed Evidence Claims",
        "",
        "| Claim ID | Type | Statement | Evidence IDs |",
        "|---|---|---|---|",
    ]

    for claim in data["claims"]:
        ev_str = ", ".join(f"`{eid}`" for eid in claim["evidence_ids"])
        stmt = str(claim["statement"]).replace("|", "\\|").replace("\n", " ")
        lines.append(
            f"| `{claim['claim_id']}` | `{claim['claim_type']}` | {stmt} | {ev_str} |"
        )

    lines.extend(["", "## 3. Ranked Hypotheses", ""])
    if data["ranked_hypotheses"]:
        for idx, hyp in enumerate(data["ranked_hypotheses"], start=1):
            factor = hyp.get("factor", hyp.get("term", f"hypothesis_{idx}"))
            z_stat = hyp.get("z_stat")
            p_val = hyp.get("p_value")
            ci = hyp.get("ci")
            details = []
            if z_stat is not None:
                details.append(f"z={float(z_stat):.3f}")
            if p_val is not None:
                details.append(f"p={float(p_val):.4g}")
            if ci is not None:
                details.append(f"CI={ci}")
            suffix = f" ({', '.join(details)})" if details else ""
            lines.append(f"{idx}. **`{factor}`**{suffix}")
    else:
        lines.append("- No statistically significant causal factors ranked above normal variation.")

    lines.extend(["", "## 4. Proposed Evidence Requests (`D-12` `PROPOSED` Only)", ""])
    if data["proposed_evidence_requests"]:
        for req in data["proposed_evidence_requests"]:
            lines.append(
                f"- **`{req.get('req_id', 'req')}`** (`status={req.get('status', 'PROPOSED')}`): "
                f"{req.get('hypothesis', '')} — Experiment: {req.get('proposed_experiment', '')}"
            )
    else:
        lines.append("- None proposed for this window.")

    lines.extend(
        [
            "",
            "## 5. Limitations & Confounding Caveats",
            "",
            "> [!warning] Correlation != Proven Causation (`HYPOTHESIS-NEEDS-EXPERIMENT`)",
            "> `parts_since_maintenance` correlates strongly with mid-run batch transitions in S1 "
            "($r \\approx 0.866$, $\\text{VIF} = 4.0$) and requires controlled verification.",
            "",
        ]
    )
    for lim in data["limitations"]:
        lines.append(f"- {lim}")

    if verification is not None:
        lines.extend(
            [
                "",
                "## 6. Verification Gate",
                "",
                f"- **Passed:** `{verification.passed}`",
                f"- **Checked Claims:** `{verification.checked_claims}`",
                f"- **Checked Evidence IDs:** `{verification.checked_evidence_ids}`",
            ]
        )
        if verification.errors:
            for err in verification.errors:
                lines.append(f"- **Violation:** {err}")

    return "\n".join(lines).rstrip() + "\n"


def save_report_artifacts(
    report: InvestigationReport | dict[str, Any],
    output_dir: str | Path,
    *,
    verification: VerificationResult | None = None,
) -> tuple[Path, Path]:
    """Write <run_id>_report.json and <run_id>_report.md into output_dir."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rep = (
        report
        if isinstance(report, InvestigationReport)
        else InvestigationReport.model_validate(report)
    )
    json_path = out_dir / f"{rep.run_id}_report.json"
    md_path = out_dir / f"{rep.run_id}_report.md"
    json_path.write_text(render_report_json(rep, verification=verification), encoding="utf-8")
    md_path.write_text(render_report_markdown(rep, verification=verification), encoding="utf-8")
    return json_path, md_path
