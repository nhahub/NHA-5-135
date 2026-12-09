"""Offline smoke & acceptance tests for P8 10-seed OBJ-4, OBJ-5 metamorphic, CLI demo, and Streamlit viewer."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from aws_capstone_project.cli_demo import main as cli_demo_main
from aws_capstone_project.eval.runner import (
    run_obj5_metamorphic_test,
    run_ten_seed_evaluation,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
VIEWER_APP_PATH = REPO_ROOT / "src" / "aws_capstone_project" / "viewer" / "app.py"


def test_obj4_ten_seed_evaluation_at_least_9_of_10(tmp_path: Path) -> None:
    report = run_ten_seed_evaluation(
        mode="offline",
        output_dir=tmp_path / "eval_out",
        write_report=True,
    )
    assert report["total_runs"] == 10
    assert report["s1_total"] == 5
    assert report["s8_total"] == 5
    assert report["correct_runs"] >= 9, (
        f"OBJ-4 failed: {report['correct_runs']}/10 "
        f"(S1={report['s1_correct']}/5, S8={report['s8_correct']}/5, "
        f"failures={[ (r['scenario'], r['seed'], r['top_ranked_factor']) for r in report['per_run'] if not r['correct'] ]})"
    )
    assert report["obj4_passed"] is True
    assert report["s8_cusum_fpr"] <= 0.02 or report["s8_cusum_false_alarms"] == 0
    assert (tmp_path / "eval_out" / "eval_report.json").is_file()


def test_obj5_metamorphic_post_as_of_invariance(tmp_path: Path) -> None:
    res = run_obj5_metamorphic_test(
        scenario="S1",
        seed=11,
        output_dir=tmp_path / "obj5",
    )
    assert res["obj5_invariant"] is True, f"OBJ-5 diffs detected: {res['diffs']}"
    assert res["diffs"] == {}
    assert res["injected_future_parts"] == 3
    assert res["injected_future_quarantine"] == 2
    assert res["injected_future_snapshots"] == 1


def test_cli_demo_offline_smoke_and_viewer_apptest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    demo_dir = tmp_path / "demo_out"
    rc = cli_demo_main(
        [
            "--mode",
            "offline",
            "--output-dir",
            str(demo_dir),
            "--num-parts",
            "300",
            "--skip-eval",
        ]
    )
    assert rc == 0
    summary_path = demo_dir / "demo_summary.json"
    assert summary_path.is_file()
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    assert summary["all_objectives_passed"] is True
    assert summary["obj2_oracle"]["linkage_ok"] is True
    assert summary["obj5_metamorphic"]["obj5_invariant"] is True
    assert summary["obj6_resource_audit"]["active_billable_count"] == 0
    assert summary["investigation"]["verification"]["passed"] is True

    # 1) AppTest over staged local demo directory
    monkeypatch.setenv("RCIA_VIEWER_DIR", str(demo_dir))
    monkeypatch.setenv("RCIA_VIEWER_S3_BUCKET", "")
    at_local = AppTest.from_file(str(VIEWER_APP_PATH), default_timeout=30)
    at_local.run()
    assert not at_local.exception
    assert len(at_local.title) == 1
    assert len(at_local.tabs) == 2

    # 2) AppTest fallback to built-in in-memory S1 preview when directory does not exist
    monkeypatch.setenv("RCIA_VIEWER_DIR", str(tmp_path / "nonexistent_dir"))
    at_preview = AppTest.from_file(str(VIEWER_APP_PATH), default_timeout=30)
    at_preview.run()
    assert not at_preview.exception
    assert len(at_preview.title) == 1
    assert len(at_preview.tabs) == 2

    # 3) Verify Factorio 10-part belt HTML renders ✅/❌ and Step +1 advances cursor
    html_blocks = [m.value for m in at_preview.markdown if "Conveyor Output" in m.value]
    assert len(html_blocks) == 1
    assert "✅" in html_blocks[0] or "❌" in html_blocks[0]
    before_cursor = int(at_preview.session_state["part_cursor"])
    step_btns = [b for b in at_preview.button if "Step +1" in b.label]
    assert len(step_btns) == 1
    step_btns[0].click().run()
    assert not at_preview.exception
    assert int(at_preview.session_state["part_cursor"]) >= before_cursor + 1

    # 4) Verify S3 part image loader with moto and Inspect ❌ click switches to Tab 2
    from moto import mock_aws
    import boto3
    from aws_capstone_project.viewer.app import TAB_INV, _load_part_image_bytes

    _load_part_image_bytes.clear()
    with mock_aws():
        s3 = boto3.client("s3", region_name="us-east-1")
        s3.create_bucket(Bucket="test-img-bkt")
        s3.put_object(Bucket="test-img-bkt", Key="images/test_715/def_front/sample.jpeg", Body=b"JPEG_BYTES")
        assert _load_part_image_bytes("def_front/sample.jpeg", "test-img-bkt", "us-east-1") == b"JPEG_BYTES"
        assert _load_part_image_bytes("def_front/missing.jpeg", "test-img-bkt", "us-east-1") is None

    insp_btns = [b for b in at_preview.button if "Inspect ❌" in b.label]
    if insp_btns:
        insp_btns[0].click().run()
        assert not at_preview.exception
        assert at_preview.session_state["nav_tabs"] == TAB_INV
