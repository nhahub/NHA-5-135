"""Offline tests for P7 Guarded Tools, Evidence/Claim Verifier, Bedrock Stubber loop & Reports."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import boto3
import pytest
from botocore.stub import Stubber
from pydantic import ValidationError

from aws_capstone_project.agent.bedrock_agent import (
    AgentVerificationError,
    run_investigation,
)
from aws_capstone_project.agent.report import (
    render_report_json,
    render_report_markdown,
    save_report_artifacts,
)
from aws_capstone_project.agent.tools import (
    ToolContext,
    defect_rate_by_batch_and_window,
    dispatch_tool,
    get_bedrock_tool_config,
    hypothesis_scorer,
    maintenance_history,
    manual_lookup,
    propose_evidence_request,
    sensor_summaries,
)
from aws_capstone_project.agent.verifier import verify_report
from aws_capstone_project.config import DEFAULT_BEDROCK_MODEL, SONNET_BEDROCK_MODEL
from aws_capstone_project.lakehouse.athena_lakehouse import LocalDuckDBBackend
from aws_capstone_project.lakehouse.ddb_store import InMemoryStateStore
from aws_capstone_project.sim.simulator import simulate_run
from aws_capstone_project.stream.consumer_join import consume_and_join_events


def _prepare_s1_context(tmp_path: Path) -> tuple[ToolContext, float]:
    sim = simulate_run(scenario="S1", seed=11, inject_faults=False)
    consume_and_join_events(sim.events, run_id=sim.run_id, output_dir=tmp_path)

    lake = LocalDuckDBBackend(tmp_path)
    state = InMemoryStateStore()
    for snap in sim.snapshots:
        state.write_snapshot(
            run_id=sim.run_id,
            effective_ts=snap["effective_ts"],
            active_batch=snap["active_batch"],
            parts_since_maintenance=snap["parts_since_maintenance"],
            maintenance_event=snap.get("maintenance_event"),
        )

    as_of = sim.oracle_manifest[-1].ts_exit + 10.0
    ctx = ToolContext(
        run_id=sim.run_id,
        as_of=as_of,
        lakehouse_backend=lake,
        state_backend=state,
    )
    return ctx, as_of


def test_six_pydantic_tools_as_of_enforcement_and_proposed_hardcode(tmp_path: Path) -> None:
    ctx, as_of = _prepare_s1_context(tmp_path)
    tool_cfg = get_bedrock_tool_config()
    tool_names = [t["toolSpec"]["name"] for t in tool_cfg["tools"]]
    assert set(tool_names) == {
        "defect_rate_by_batch_and_window",
        "sensor_summaries",
        "maintenance_history",
        "hypothesis_scorer",
        "manual_lookup",
        "propose_evidence_request",
    }

    # Extra unknown field rejected by Pydantic extra="forbid"
    with pytest.raises(ValidationError):
        dispatch_tool("defect_rate_by_batch_and_window", {"unexpected": 1}, ctx)

    # run_id mismatch rejected
    with pytest.raises(ValueError, match="run_id mismatch"):
        dispatch_tool("defect_rate_by_batch_and_window", {"run_id": "other_run"}, ctx)

    # Future requested as_of is clamped to ctx.as_of
    dr = defect_rate_by_batch_and_window(ctx, {"as_of": as_of + 99999.0})
    assert dr["as_of"] == as_of
    assert dr["total_completed_parts"] == 1000
    assert dr["evidence_id"] in ctx.evidence_pool

    ss = sensor_summaries(ctx, {})
    assert len(ss["batches"]) == 2
    assert ss["evidence_id"] in ctx.evidence_pool

    mh = maintenance_history(ctx, {})
    assert mh["snapshots_count"] == 2
    assert mh["parts_since_maintenance_range"] == [1, 1000]
    assert mh["evidence_id"] in ctx.evidence_pool

    hs = hypothesis_scorer(ctx, {})
    assert hs["status"] == "cause_ranked"
    assert hs["top_ranked_factor"] == "material_batch"
    assert "EV-SCORER-PRIMARY" in ctx.evidence_pool
    assert "EV-SCORER-CUSUM" in ctx.evidence_pool
    assert "EV-SCORER-CONFOUNDING" in ctx.evidence_pool

    ml = manual_lookup(ctx, {"section_id": "SEC-3"})
    assert ml["matched_count"] == 1
    assert "EV-MANUAL-SEC-3" in ctx.evidence_pool

    # Propose evidence request always hardcodes status="PROPOSED"
    req = propose_evidence_request(
        ctx,
        {
            "hypothesis": "Incoming Batch_B alloy variance vs tool wear",
            "proposed_experiment": "Staggered A/B Batch_A/Batch_B trial after calibration",
            "target_batch_or_channel": "Batch_B",
            "rationale": "Batch contrast significant while M1 sensors remain nominal",
            "evidence_ids": ["EV-SCORER-PRIMARY", "EV-SCORER-CONFOUNDING"],
        },
    )
    assert req["status"] == "PROPOSED"
    assert ctx.state_backend.list_proposed_requests(ctx.run_id)[0]["status"] == "PROPOSED"


def test_evidence_id_verifier_and_typed_claim_validator(tmp_path: Path) -> None:
    ctx, as_of = _prepare_s1_context(tmp_path)
    defect_rate_by_batch_and_window(ctx, {})
    hs = hypothesis_scorer(ctx, {})

    base_report = {
        "run_id": ctx.run_id,
        "as_of": as_of,
        "status": "cause_ranked",
        "top_ranked_factor": "material_batch",
        "summary": "Batch_B exhibits higher predicted defect rate while M1 sensors remain nominal.",
        "claims": [
            {
                "claim_id": "C1",
                "claim_type": "OBSERVED",
                "statement": "Batch_B predicted defect rate is higher than Batch_A.",
                "evidence_ids": ["EV-BATCH-SUMMARY"],
            },
            {
                "claim_id": "C2",
                "claim_type": "HYPOTHESIS-NEEDS-EXPERIMENT",
                "statement": "parts_since_maintenance confounds Batch_B and requires a controlled experiment.",
                "evidence_ids": ["EV-SCORER-CONFOUNDING"],
            },
        ],
        "ranked_hypotheses": hs["ranked_factors"],
        "proposed_evidence_requests": [],
        "limitations": ["Confounded with parts_since_maintenance."],
    }

    ok = verify_report(base_report, ctx.evidence_pool, scorer_result=hs)
    assert ok.passed is True

    # 1) Fabricated evidence_id rejected
    bad_ev = json.loads(json.dumps(base_report))
    bad_ev["claims"][0]["evidence_ids"] = ["EV-DOES-NOT-EXIST"]
    res_bad_ev = verify_report(bad_ev, ctx.evidence_pool, scorer_result=hs)
    assert res_bad_ev.passed is False
    assert any("unknown" in e.lower() for e in res_bad_ev.errors)

    # 2) Empty evidence_ids rejected
    empty_ev = json.loads(json.dumps(base_report))
    empty_ev["claims"][0]["evidence_ids"] = []
    assert verify_report(empty_ev, ctx.evidence_pool, scorer_result=hs).passed is False

    # 3) OBSERVED causal claim blaming batch/maintenance rejected
    bad_obs = json.loads(json.dumps(base_report))
    bad_obs["claims"][0]["statement"] = "Material batch caused the spike in defects."
    res_obs = verify_report(bad_obs, ctx.evidence_pool, scorer_result=hs)
    assert res_obs.passed is False
    assert any("OBSERVED" in e for e in res_obs.errors)

    # 4) Claiming an experiment was already executed rejected
    bad_exec = json.loads(json.dumps(base_report))
    bad_exec["claims"][1]["statement"] = "The experiment was already executed and confirmed batch causality."
    assert verify_report(bad_exec, ctx.evidence_pool, scorer_result=hs).passed is False

    # 5) Missing HYPOTHESIS-NEEDS-EXPERIMENT when cause_ranked rejected
    no_hyp = json.loads(json.dumps(base_report))
    no_hyp["claims"] = [base_report["claims"][0]]
    assert verify_report(no_hyp, ctx.evidence_pool, scorer_result=hs).passed is False


def test_bedrock_agent_stubber_converse_retry_loop_and_report_rendering(
    tmp_path: Path, dummy_session: boto3.Session
) -> None:
    ctx, as_of = _prepare_s1_context(tmp_path)

    bedrock_ctrl = dummy_session.client("bedrock", region_name="us-east-1")
    bedrock_rt = dummy_session.client("bedrock-runtime", region_name="us-east-1")
    ctrl_stub = Stubber(bedrock_ctrl)
    rt_stub = Stubber(bedrock_rt)

    now = datetime(2026, 12, 8, tzinfo=timezone.utc)
    resolved_sonnet = f"{SONNET_BEDROCK_MODEL}-20260101-v1:0"
    ctrl_stub.add_response(
        "list_inference_profiles",
        {
            "inferenceProfileSummaries": [
                {
                    "inferenceProfileName": DEFAULT_BEDROCK_MODEL,
                    "createdAt": now,
                    "updatedAt": now,
                    "inferenceProfileArn": "arn:aws:bedrock:us-east-1:123456789012:inference-profile/haiku",
                    "models": [{"modelArn": "arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-pro-v1:0"}],
                    "inferenceProfileId": f"{DEFAULT_BEDROCK_MODEL}-20251001-v1:0",
                    "status": "ACTIVE",
                    "type": "SYSTEM_DEFINED",
                },
                {
                    "inferenceProfileName": SONNET_BEDROCK_MODEL,
                    "createdAt": now,
                    "updatedAt": now,
                    "inferenceProfileArn": "arn:aws:bedrock:us-east-1:123456789012:inference-profile/sonnet",
                    "models": [{"modelArn": "arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-2-lite-v1:0"}],
                    "inferenceProfileId": resolved_sonnet,
                    "status": "ACTIVE",
                    "type": "SYSTEM_DEFINED",
                },
            ]
        },
    )

    # Turn 1: agent invokes batch summary + hypothesis_scorer + propose_evidence_request
    rt_stub.add_response(
        "converse",
        {
            "output": {
                "message": {
                    "role": "assistant",
                    "content": [
                        {"toolUse": {"toolUseId": "t1", "name": "defect_rate_by_batch_and_window", "input": {}}},
                        {"toolUse": {"toolUseId": "t2", "name": "hypothesis_scorer", "input": {}}},
                        {
                            "toolUse": {
                                "toolUseId": "t3",
                                "name": "propose_evidence_request",
                                "input": {
                                    "hypothesis": "Batch_B vs parts_since_maintenance confounding",
                                    "proposed_experiment": "Randomized lot split test",
                                    "target_batch_or_channel": "Batch_B",
                                    "rationale": "r~0.866 confounding requires controlled A/B test",
                                    "evidence_ids": ["EV-BATCH-SUMMARY"],
                                },
                            }
                        },
                    ],
                }
            },
            "stopReason": "tool_use",
            "usage": {"inputTokens": 100, "outputTokens": 50, "totalTokens": 150},
            "metrics": {"latencyMs": 20},
        },
    )

    # Turn 2: agent returns draft with fabricated evidence_id -> triggers retry feedback
    bad_draft = {
        "run_id": ctx.run_id,
        "as_of": as_of,
        "status": "cause_ranked",
        "top_ranked_factor": "material_batch",
        "summary": "Batch_B shows elevated predicted defect rate.",
        "claims": [
            {
                "claim_id": "C1",
                "claim_type": "OBSERVED",
                "statement": "Batch_B has higher predicted defect rate than Batch_A.",
                "evidence_ids": ["EV-FABRICATED-999"],
            }
        ],
        "ranked_hypotheses": [],
        "proposed_evidence_requests": [],
        "limitations": [],
    }
    rt_stub.add_response(
        "converse",
        {
            "output": {"message": {"role": "assistant", "content": [{"text": json.dumps(bad_draft)}]}},
            "stopReason": "end_turn",
            "usage": {"inputTokens": 100, "outputTokens": 50, "totalTokens": 150},
            "metrics": {"latencyMs": 20},
        },
    )

    # Turn 3: agent fixes draft using real evidence_ids and required HYPOTHESIS-NEEDS-EXPERIMENT
    good_draft = {
        "run_id": ctx.run_id,
        "as_of": as_of,
        "status": "cause_ranked",
        "top_ranked_factor": "material_batch",
        "summary": "Batch_B exhibits significantly higher predicted defect rate while M1 sensors remain nominal.",
        "claims": [
            {
                "claim_id": "C1",
                "claim_type": "OBSERVED",
                "statement": "Batch_B predicted defect rate exceeds Batch_A as_of end-of-run.",
                "evidence_ids": ["EV-BATCH-SUMMARY"],
            },
            {
                "claim_id": "C2",
                "claim_type": "INFERRED",
                "statement": "Clustered logistic regression ranks material_batch as top candidate factor.",
                "evidence_ids": ["EV-SCORER-PRIMARY"],
            },
            {
                "claim_id": "C3",
                "claim_type": "HYPOTHESIS-NEEDS-EXPERIMENT",
                "statement": "parts_since_maintenance correlates with Batch_B and requires an experiment.",
                "evidence_ids": ["EV-SCORER-CONFOUNDING"],
            },
        ],
        "ranked_hypotheses": [{"factor": "material_batch", "z_stat": 3.5, "p_value": 0.0004}],
        "proposed_evidence_requests": [
            {
                "req_id": "req-1",
                "status": "PROPOSED",
                "hypothesis": "Batch_B vs tool wear",
                "proposed_experiment": "Randomized lot split test",
                "evidence_ids": ["EV-SCORER-CONFOUNDING"],
            }
        ],
        "limitations": ["parts_since_maintenance confounded (r~0.866, VIF=4.0)."],
    }
    rt_stub.add_response(
        "converse",
        {
            "output": {"message": {"role": "assistant", "content": [{"text": json.dumps(good_draft)}]}},
            "stopReason": "end_turn",
            "usage": {"inputTokens": 120, "outputTokens": 80, "totalTokens": 200},
            "metrics": {"latencyMs": 25},
        },
    )

    with ctrl_stub, rt_stub:
        out = run_investigation(
            run_id=ctx.run_id,
            as_of=as_of,
            lakehouse_backend=ctx.lakehouse_backend,
            state_backend=ctx.state_backend,
            model_id=SONNET_BEDROCK_MODEL,
            bedrock_client=bedrock_ctrl,
            runtime_client=bedrock_rt,
        )

    assert out.resolved_model_id == resolved_sonnet
    assert out.turns_used == 3
    assert out.retries_used == 1
    assert out.verification.passed is True

    # Render & save JSON + Obsidian Markdown artifacts
    json_str = render_report_json(out.report, verification=out.verification)
    md_str = render_report_markdown(out.report, verification=out.verification)
    assert json.loads(json_str)["verification"]["passed"] is True
    assert "[[TECHNICAL_SPEC]]" in md_str
    assert "> [!warning]" in md_str
    assert "HYPOTHESIS-NEEDS-EXPERIMENT" in md_str

    j_path, m_path = save_report_artifacts(out.report, tmp_path / "reports", verification=out.verification)
    assert j_path.is_file() and m_path.is_file()


def test_bedrock_agent_exceeding_max_retries_raises(
    tmp_path: Path, dummy_session: boto3.Session
) -> None:
    ctx, as_of = _prepare_s1_context(tmp_path)
    bedrock_ctrl = dummy_session.client("bedrock", region_name="us-east-1")
    bedrock_rt = dummy_session.client("bedrock-runtime", region_name="us-east-1")
    ctrl_stub = Stubber(bedrock_ctrl)
    rt_stub = Stubber(bedrock_rt)

    ctrl_stub.add_response("list_inference_profiles", {"inferenceProfileSummaries": []})
    for _ in range(2):
        rt_stub.add_response(
            "converse",
            {
                "output": {"message": {"role": "assistant", "content": [{"text": "not json"}]}},
                "stopReason": "end_turn",
                "usage": {"inputTokens": 10, "outputTokens": 5, "totalTokens": 15},
                "metrics": {"latencyMs": 5},
            },
        )

    with ctrl_stub, rt_stub:
        with pytest.raises(AgentVerificationError, match="max_retries=1"):
            run_investigation(
                run_id=ctx.run_id,
                as_of=as_of,
                lakehouse_backend=ctx.lakehouse_backend,
                state_backend=ctx.state_backend,
                bedrock_client=bedrock_ctrl,
                runtime_client=bedrock_rt,
                max_retries=1,
            )


def test_extract_json_payload_handles_nova_thinking_and_prose() -> None:
    from aws_capstone_project.agent.bedrock_agent import _extract_json_payload

    raw = (
        "<thinking>Checking evidence ids.</thinking>\n"
        "Here is the report:\n"
        '{"run_id": "r1", "as_of": 100.0, "status": "normal_variation", "claims": []}\n'
        "End of report."
    )
    parsed = _extract_json_payload(raw)
    assert parsed["run_id"] == "r1"
    assert parsed["status"] == "normal_variation"
