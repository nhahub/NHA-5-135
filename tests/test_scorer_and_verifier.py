"""Tests for OBJ-4 (5x S1 + 5x S8 evaluation), sample guards, and Bedrock verifier."""

from __future__ import annotations

from typing import Any

from aws_capstone_project.agent.bedrock_agent import run_investigation
from aws_capstone_project.agent.scorer import score_hypotheses
from aws_capstone_project.agent.tools import GuardedToolset
from aws_capstone_project.agent.verifier import InvestigationReport, TypedClaim, verify_report
from aws_capstone_project.sim.simulator import generate_run
from aws_capstone_project.stream.consumer_join import join_and_aggregate


def test_obj4_ten_eval_seeds_s1_and_s8() -> None:
    s1_seeds = [11, 22, 33, 44, 55]
    s8_seeds = [66, 77, 88, 99, 111]
    correct = 0

    for seed in s1_seeds:
        run = generate_run("S1", seed=seed, n_parts=1000, inject_faults=True)
        lake_df, _ = join_and_aggregate(run)
        res = score_hypotheses(lake_df)
        if res["ranked_causes"] and res["ranked_causes"][0]["factor"] == "material_batch":
            correct += 1

    for seed in s8_seeds:
        run = generate_run("S8", seed=seed, n_parts=1000, inject_faults=True)
        lake_df, _ = join_and_aggregate(run)
        res = score_hypotheses(lake_df)
        if res["status"] == "normal_variation" and not res["ranked_causes"]:
            correct += 1

    assert correct >= 9, f"Expected >= 9/10 correct cause rankings, got {correct}/10"


def test_min_sample_guard_and_proposed_only() -> None:
    run = generate_run("S1", seed=7, n_parts=120, inject_faults=False)
    lake_df, _ = join_and_aggregate(run)
    res = score_hypotheses(lake_df)
    assert res["status"] == "inconclusive"

    toolset = GuardedToolset(lake_df, run.maintenance_events, run.state_snapshots)
    req = toolset.dispatch(
        "propose_evidence_request",
        {
            "run_id": run.run_id,
            "hypothesis": "Batch B porosity increase",
            "rationale": "Elevated defect rate in Batch B with nominal M1 sensors",
            "evidence_ids": ["EV-TEST-1"],
        },
    )
    assert req["evidence_request"]["status"] == "PROPOSED"


def test_verifier_and_mocked_bedrock_converse() -> None:
    run = generate_run("S1", seed=11, n_parts=400, inject_faults=False)
    lake_df, _ = join_and_aggregate(run)
    as_of = float(lake_df["ts_enter"].max() + 5.0)
    toolset = GuardedToolset(lake_df, run.maintenance_events, run.state_snapshots)

    class _FakeBedrock:
        def __init__(self) -> None:
            self.step = 0

        def converse(self, **kwargs: Any) -> dict[str, Any]:
            self.step += 1
            if self.step == 1:
                return {
                    "output": {
                        "message": {
                            "role": "assistant",
                            "content": [
                                {
                                    "toolUse": {
                                        "toolUseId": "tu-1",
                                        "name": "hypothesis_scorer",
                                        "input": {"run_id": run.run_id, "as_of": as_of},
                                    }
                                }
                            ],
                        }
                    }
                }
            report = InvestigationReport(
                run_id=run.run_id,
                as_of=as_of,
                summary="Batch shift ranked first with nominal M1 sensors.",
                primary_finding="material_batch",
                claims=[
                    TypedClaim(
                        statement="Batch B defect rate exceeds Batch A while sensors remain nominal.",
                        claim_type="INFERRED",
                        evidence_ids=[f"EV-SCORE-{run.run_id}"],
                    )
                ],
            )
            return {
                "output": {
                    "message": {
                        "role": "assistant",
                        "content": [{"text": report.model_dump_json()}],
                    }
                }
            }

    out = run_investigation(run.run_id, as_of, toolset, bedrock_client=_FakeBedrock())
    assert out["status"] == "verified"

    bad_report = InvestigationReport(
        run_id=run.run_id,
        as_of=as_of,
        summary="Bad report",
        primary_finding="material_batch",
        claims=[
            TypedClaim(
                statement="Material batch caused all defects.",
                claim_type="OBSERVED",
                evidence_ids=["EV-FAKE-999"],
            )
        ],
    )
    errs = verify_report(bad_report, toolset.evidence_pool)
    assert len(errs) == 2
