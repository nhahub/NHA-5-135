"""Tests for P0 specs, REV-06 ML label/leakage guards, and OBJ-2 clean/faulted linkage."""

from __future__ import annotations

import math
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

from aws_capstone_project.ml.inference import score_probabilities
from aws_capstone_project.ml.leakage import cluster_near_duplicates
from aws_capstone_project.ops.p0_bootstrap import bootstrap
from aws_capstone_project.sim.simulator import generate_run
from aws_capstone_project.stream.consumer_join import join_and_aggregate, write_parquet_outputs


def test_p0_dry_run_specs() -> None:
    res = bootstrap(env="dev", dry_run=True)
    assert res["dry_run"] is True
    assert res["budget_limit_usd"] == 40.0
    sids = {s["Sid"] for s in res["iam_policy"]["Statement"]}
    assert {"S3PrefixList", "S3ObjectRW", "DynamoDBState", "BedrockInvoke"} <= sids


def test_rev06_explicit_class_to_idx_and_dihedral_clustering(tmp_path: Path) -> None:
    meta = {"def_front_idx": 0, "threshold": 0.65, "model_version": "resnet18-p1-v1"}
    pred = score_probabilities([0.72, 0.28], meta)
    assert pred["predicted_label"] == "def_front"
    assert math.isclose(pred["defect_score"], 0.72)

    img = Image.new("L", (128, 128), color=40)
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 30, 95, 60], fill=220)
    draw.ellipse([70, 75, 105, 110], fill=180)
    p1 = tmp_path / "orig.png"
    p2 = tmp_path / "rot90_flip.png"
    img.save(p1)
    img.rotate(90).transpose(Image.Transpose.FLIP_LEFT_RIGHT).save(p2)

    clusters = cluster_near_duplicates([p1, p2], max_hamming_dist=4)
    assert clusters[p1] == clusters[p2]


def test_obj2_clean_run_linkage_exact_vs_manifest() -> None:
    run = generate_run("S1", seed=101, n_parts=100, inject_faults=False)
    lake_df, quar_df = join_and_aggregate(run)
    assert quar_df.empty
    assert len(lake_df) == len(run.manifest) == 100
    assert (lake_df["complete"]).all()
    assert not (lake_df["overlap_flag"]).any()

    by_part = lake_df.set_index("part_id")
    for m in run.manifest:
        row = by_part.loc[m["part_id"]]
        assert row["batch_id"] == m["batch_id"]
        assert row["image_key"] == m["image_key"]
        for ch in ("spindle_temp", "feed_rate", "vibration"):
            assert row[f"{ch}_count"] == m[f"{ch}_count"]
            assert math.isclose(row[f"{ch}_mean"], m[f"{ch}_mean"], abs_tol=1e-9)
            assert math.isclose(row[f"{ch}_std"], m[f"{ch}_std"], abs_tol=1e-9)


def test_rev03_option_a_faulted_run_quarantine_and_parquet() -> None:
    run = generate_run("S1", seed=202, n_parts=300, inject_faults=True)
    lake_df, quar_df = join_and_aggregate(run)
    assert len(lake_df) == 300
    assert not quar_df.empty
    assert (lake_df["complete"] == False).any()  # noqa: E712

    with tempfile.TemporaryDirectory() as tmp:
        lake_p, quar_p = write_parquet_outputs(lake_df, quar_df, Path(tmp), run.run_id)
        assert lake_p.exists() and quar_p.exists()
