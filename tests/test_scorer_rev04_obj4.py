"""Offline tests for P6 Deterministic Scorer (REV-04, clustered LogReg, Bonferroni k=3, CUSUM)."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

from aws_capstone_project.agent.scorer import (
    BONFERRONI_Z_CRIT,
    calibrate_cusum_s8_dev,
    run_bernoulli_cusum,
    score_run,
)
from aws_capstone_project.config import CUSUM_FROZEN, DEV_SEEDS
from aws_capstone_project.sim.simulator import simulate_run
from aws_capstone_project.stream.consumer_join import consume_and_join_events


def _simulate_part_df(scenario: str, seed: int) -> pd.DataFrame:
    sim = simulate_run(scenario=scenario, seed=seed, inject_faults=False)
    join_res = consume_and_join_events(sim.events, run_id=sim.run_id)
    return join_res.part_summary_df


def test_scorer_s1_cause_ranked_material_batch_and_confounding_caveat() -> None:
    df_s1 = _simulate_part_df("S1", seed=11)
    res = score_run(df_s1)

    assert res["status"] == "cause_ranked"
    assert res["top_ranked_factor"] == "material_batch"
    assert res["batch_contrast"] == "Batch_B_vs_Batch_A"
    assert res["newcombe_ci"]["excludes_zero"] is True
    assert res["batch_model"]["significant"] is True
    assert res["n_parts"] == 1000

    # Confounding caveat for parts_since_maintenance (r ~ 0.866, VIF ~ 4.0)
    caveat = res["confounding_caveat"]
    assert caveat["variable"] == "parts_since_maintenance"
    assert caveat["claim_type"] == "HYPOTHESIS-NEEDS-EXPERIMENT"
    assert caveat["excluded_from_primary_logreg"] is True
    assert math.isclose(abs(caveat["pearson_r_with_batch"]), math.sqrt(3.0) / 2.0, abs_tol=0.02)
    assert math.isclose(caveat["vif_with_batch"], 4.0, abs_tol=0.25)


def test_scorer_s8_normal_variation_and_not_applicable_batch_contrast() -> None:
    df_s8 = _simulate_part_df("S8", seed=201)
    res = score_run(df_s8)

    assert res["status"] == "normal_variation"
    assert res["top_ranked_factor"] == "normal_variation"
    assert res["batch_contrast"] == "not_applicable"
    assert res["batch_model"] == "not_applicable"
    assert res["newcombe_ci"] is None


def test_scorer_insufficient_sample_zero_variance_and_collinearity_guards() -> None:
    df_s1 = _simulate_part_df("S1", seed=11)

    # 1) < 200 parts -> inconclusive
    res_small = score_run(df_s1.iloc[:150].copy())
    assert res_small["status"] == "inconclusive"
    assert res_small["reason"] == "insufficient_sample"

    # 2) >= 200 parts but < 20 defects -> inconclusive
    df_few_def = df_s1.iloc[:250].copy()
    df_few_def["predicted_label"] = "ok_front"
    df_few_def.iloc[:10, df_few_def.columns.get_loc("predicted_label")] = "def_front"
    res_few_def = score_run(df_few_def)
    assert res_few_def["status"] == "inconclusive"
    assert res_few_def["reason"] == "insufficient_sample"

    # 3) std == 0 on a continuous channel -> inconclusive
    df_zero_var = df_s1.copy()
    df_zero_var["spindle_temp_mean"] = 65.0
    res_zv = score_run(df_zero_var)
    assert res_zv["status"] == "inconclusive"
    assert res_zv["reason"] == "collinearity_or_zero_variance"

    # 4) Exact collinearity between two channels -> inconclusive
    df_col = df_s1.copy()
    df_col["feed_rate_mean"] = 2.0 * df_col["spindle_temp_mean"] + 1.0
    res_col = score_run(df_col)
    assert res_col["status"] == "inconclusive"
    assert res_col["reason"] == "collinearity_or_zero_variance"


def test_scorer_nan_rows_and_image_key_groups_mask_alignment() -> None:
    df_s1 = _simulate_part_df("S1", seed=22)
    # Inject NaNs across different rows/columns (including missing image_key & missing sensor means)
    df_nan = df_s1.copy()
    df_nan.loc[0:4, "spindle_temp_mean"] = np.nan
    df_nan.loc[10:14, "vibration_mean"] = np.nan
    df_nan.loc[20:22, "image_key"] = None

    res = score_run(df_nan)
    assert res["n_input_rows"] == 1000
    assert res["n_parts"] == 987
    assert res["status"] == "cause_ranked"
    assert res["top_ranked_factor"] == "material_batch"


def test_scorer_bonferroni_k3_threshold_and_sensor_cause_ranking() -> None:
    rng = np.random.default_rng(777)
    n = 800
    spindle = rng.normal(65.0, 1.2, size=n)
    feed = rng.normal(120.0, 2.5, size=n)
    vib = rng.normal(0.45, 0.05, size=n)
    # Strong causal effect on spindle_temp only
    logit = -1.8 + 1.6 * ((spindle - 65.0) / 1.2)
    probs = 1.0 / (1.0 + np.exp(-logit))
    labels = np.where(rng.random(n) < probs, "def_front", "ok_front")
    df_sensor = pd.DataFrame(
        {
            "part_id": [f"P{i:04d}" for i in range(n)],
            "batch_id": ["Batch_A"] * n,
            "image_key": [f"img_{i}.png" for i in range(n)],
            "predicted_label": labels,
            "spindle_temp_mean": spindle,
            "feed_rate_mean": feed,
            "vibration_mean": vib,
            "ts_enter": np.arange(n, dtype=float),
        }
    )

    res = score_run(df_sensor)
    assert res["status"] == "cause_ranked"
    assert res["top_ranked_factor"] == "spindle_temp"
    assert res["sensors"]["spindle_temp"]["significant"] is True
    assert abs(res["sensors"]["spindle_temp"]["z_stat"]) > BONFERRONI_Z_CRIT
    assert res["sensors"]["feed_rate"]["significant"] is False
    assert res["sensors"]["vibration"]["significant"] is False


def test_cusum_s8_dev_calibration_and_under_2_percent_fpr() -> None:
    cal = calibrate_cusum_s8_dev()
    assert cal["calibrated_fpr"] < 0.02
    assert cal["params"].h >= CUSUM_FROZEN.h
    assert cal["dev_seeds"] == DEV_SEEDS["S8"]

    # Verify across S8 dev seeds
    for s8_seed in DEV_SEEDS["S8"]:
        df_s8 = _simulate_part_df("S8", seed=s8_seed)
        res = score_run(df_s8)
        assert res["cusum"]["h"] == cal["calibrated_h"]
        assert res["cusum"]["alarm_triggered"] is False

    # Verify upward shift (p1=0.25) reliably triggers alarm
    rng = np.random.default_rng(314)
    shifted = rng.binomial(1, 0.25, size=1000)
    alarm_res = run_bernoulli_cusum(shifted)
    assert alarm_res["alarm_triggered"] is True
    assert alarm_res["first_alarm_index"] is not None
