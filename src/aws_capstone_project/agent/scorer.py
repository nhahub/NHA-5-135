"""P6 deterministic statistical scorer (REV-04): clustered LogReg, Bonferroni k=3, CUSUM."""

from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import norm
from statsmodels.tools.sm_exceptions import PerfectSeparationError

from aws_capstone_project.config import CHANNELS, CUSUM_FROZEN, DEV_SEEDS, CusumParams

MIN_SAMPLE_PARTS = 200
MIN_SAMPLE_DEFECTS = 20
MAX_CONDITION_NUMBER = 1e6
BONFERRONI_K = 3
BONFERRONI_ALPHA = 0.05 / BONFERRONI_K
BONFERRONI_Z_CRIT = float(norm.ppf(1.0 - BONFERRONI_ALPHA / 2.0))  # ~2.39398
WALD_95_Z_CRIT = float(norm.ppf(0.975))  # ~1.95996

_SENSOR_MEAN_COLS: tuple[str, ...] = tuple(f"{ch}_mean" for ch in CHANNELS)


def wilson_ci(successes: int, total: int, z: float = WALD_95_Z_CRIT) -> tuple[float, float]:
    """Wilson score confidence interval for a single binomial proportion."""
    if total <= 0:
        return (0.0, 1.0)
    p = successes / total
    z2 = z * z
    denom = 1.0 + z2 / total
    center = (p + z2 / (2.0 * total)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * total)) / total)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def newcombe_two_proportion_ci(
    d1: int, n1: int, d2: int, n2: int, z: float = WALD_95_Z_CRIT
) -> dict[str, Any]:
    """Newcombe (1998) Method 10 two-proportion 95% CI for p2 - p1."""
    if n1 <= 0 or n2 <= 0:
        return {
            "p1": None,
            "p2": None,
            "diff": None,
            "ci_low": None,
            "ci_high": None,
            "excludes_zero": False,
        }
    p1 = d1 / n1
    p2 = d2 / n2
    l1, u1 = wilson_ci(d1, n1, z=z)
    l2, u2 = wilson_ci(d2, n2, z=z)
    diff = p2 - p1
    ci_low = diff - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    ci_high = diff + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    return {
        "p1": float(p1),
        "p2": float(p2),
        "diff": float(diff),
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
        "excludes_zero": bool(ci_low > 0.0 or ci_high < 0.0),
    }


def _max_cusum_score(y_seq: np.ndarray, k: float) -> tuple[float, float, int | None, float]:
    """Fast scalar pass returning (max_s, final_s, first_ge_idx_dummy, 0)."""
    # Note: threshold check happens in run_bernoulli_cusum
    s = 0.0
    max_s = 0.0
    for val in y_seq:
        s = s + (float(val) - k)
        if s < 0.0:
            s = 0.0
        if s > max_s:
            max_s = s
    return max_s, s, None, 0.0


def run_bernoulli_cusum(
    y_ordered: Sequence[int] | np.ndarray,
    cusum_params: CusumParams | None = None,
) -> dict[str, Any]:
    """Run one-sided upward Bernoulli CUSUM S_t = max(0, S_{t-1} + (y_t - k))."""
    params = cusum_params or CUSUM_FROZEN
    k = float(params.k)
    h = float(params.h)
    arr = np.asarray(y_ordered, dtype=float)

    s = 0.0
    max_s = 0.0
    first_alarm_index: int | None = None
    for idx, val in enumerate(arr):
        s = max(0.0, s + (float(val) - k))
        if s > max_s:
            max_s = s
        if first_alarm_index is None and s >= h:
            first_alarm_index = idx

    return {
        "p0": float(params.p0),
        "p1": float(params.p1),
        "k": k,
        "h": h,
        "n_parts": int(arr.size),
        "max_cusum": float(max_s),
        "final_cusum": float(s),
        "alarm_triggered": bool(max_s >= h),
        "first_alarm_index": first_alarm_index,
    }


def calibrate_cusum_s8_dev(
    *,
    n_mc_runs: int = 1000,
    n_parts: int = 1000,
    seed: int = 42,
    target_fpr: float = 0.02,
    base_params: CusumParams = CUSUM_FROZEN,
) -> dict[str, Any]:
    """Explicit offline verification/calibration of Bernoulli CUSUM threshold h on S8 dev."""
    p0 = float(base_params.p0)
    k = float(base_params.k)
    rng = np.random.default_rng(seed)

    max_scores: list[float] = []
    for s8_seed in DEV_SEEDS["S8"]:
        s_rng = np.random.default_rng(s8_seed)
        ms, _, _, _ = _max_cusum_score(s_rng.binomial(1, p0, size=n_parts), k)
        max_scores.append(ms)

    for row in rng.binomial(1, p0, size=(n_mc_runs, n_parts)):
        ms, _, _, _ = _max_cusum_score(row, k)
        max_scores.append(ms)

    scores_arr = np.asarray(max_scores, dtype=float)
    base_fpr = float((scores_arr >= float(base_params.h)).mean())
    if base_fpr < target_fpr:
        calibrated_h = float(base_params.h)
        calibrated_fpr = base_fpr
    else:
        q = float(np.quantile(scores_arr, 1.0 - target_fpr * 0.5))
        calibrated_h = math.ceil(q * 2.0) / 2.0
        calibrated_fpr = float((scores_arr >= calibrated_h).mean())
        while calibrated_fpr >= target_fpr:
            calibrated_h += 0.5
            calibrated_fpr = float((scores_arr >= calibrated_h).mean())

    return {
        "params": CusumParams(p0=p0, p1=float(base_params.p1), k=k, h=calibrated_h),
        "config_h": float(base_params.h),
        "config_h_fpr": base_fpr,
        "calibrated_h": calibrated_h,
        "calibrated_fpr": calibrated_fpr,
        "target_fpr": target_fpr,
        "dev_runs_evaluated": int(scores_arr.size),
        "dev_seeds": list(DEV_SEEDS["S8"]),
    }


def get_calibrated_cusum_params() -> CusumParams:
    """Return frozen S8-dev-calibrated CUSUM parameters (< 2% FPR)."""
    return CUSUM_FROZEN


def _confounding_caveat_dict(
    df_clean: pd.DataFrame,
    batch_dummy: np.ndarray | None,
) -> dict[str, Any]:
    corr_val: float | None = None
    vif_val: float | None = None
    if (
        batch_dummy is not None
        and "parts_since_maintenance" in df_clean.columns
        and df_clean["parts_since_maintenance"].notna().all()
    ):
        psm = df_clean["parts_since_maintenance"].to_numpy(dtype=float)
        if np.std(psm) > 0 and np.std(batch_dummy) > 0:
            corr_val = float(np.corrcoef(psm, batch_dummy)[0, 1])
            r2 = min(corr_val * corr_val, 0.999999)
            vif_val = float(1.0 / (1.0 - r2))
    return {
        "variable": "parts_since_maintenance",
        "claim_type": "HYPOTHESIS-NEEDS-EXPERIMENT",
        "excluded_from_primary_logreg": True,
        "pearson_r_with_batch": corr_val,
        "vif_with_batch": vif_val,
        "expected_s1_r": math.sqrt(3.0) / 2.0,  # ~0.866
        "expected_s1_vif": 4.0,
        "message": (
            "parts_since_maintenance is structurally confounded with batch_id in step-shift runs "
            "(r ~ 0.866, VIF = 4.0 in S1), so it is excluded from primary logistic regression and "
            "requires a controlled experiment (HYPOTHESIS-NEEDS-EXPERIMENT) to separate batch vs. tool wear."
        ),
    }


def _inconclusive_result(
    *,
    reason: str,
    n_input_rows: int,
    n_parts: int,
    n_defects: int,
    defect_rate: float,
    batch_contrast: str,
    batch_stats: dict[str, dict[str, Any]],
    cusum: dict[str, Any],
    confounding_caveat: dict[str, Any],
) -> dict[str, Any]:
    return {
        "status": "inconclusive",
        "reason": reason,
        "top_ranked_factor": "inconclusive",
        "n_input_rows": n_input_rows,
        "n_parts": n_parts,
        "n_defects": n_defects,
        "defect_rate": defect_rate,
        "batch_contrast": batch_contrast,
        "batch_stats": batch_stats,
        "newcombe_ci": None,
        "sensors": {},
        "ranked_factors": [],
        "cusum": cusum,
        "confounding_caveat": confounding_caveat,
    }


def score_run(
    df: pd.DataFrame,
    *,
    cusum_params: CusumParams | None = None,
) -> dict[str, Any]:
    """Run REV-04 deterministic statistical scoring on completed part_summary rows."""
    required_cols = ["predicted_label", "batch_id", "image_key", *_SENSOR_MEAN_COLS]
    missing_cols = [c for c in required_cols if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns for scorer: {missing_cols}")

    if df.empty:
        return _inconclusive_result(
            reason="insufficient_sample",
            n_input_rows=0,
            n_parts=0,
            n_defects=0,
            defect_rate=0.0,
            batch_contrast="not_applicable",
            batch_stats={},
            cusum=run_bernoulli_cusum([], cusum_params=cusum_params),
            confounding_caveat=_confounding_caveat_dict(df, None),
        )

    # Unified complete-case boolean mask applied identically to y, X, and groups
    mask = (
        df["predicted_label"].isin(["def_front", "ok_front"])
        & df["batch_id"].notna()
        & (df["batch_id"].astype(str).str.len() > 0)
        & df["image_key"].notna()
        & (df["image_key"].astype(str).str.len() > 0)
    )
    for col in _SENSOR_MEAN_COLS:
        vals = pd.to_numeric(df[col], errors="coerce")
        mask = mask & vals.notna() & np.isfinite(vals)

    df_clean = df.loc[mask].copy()
    if "ts_enter" in df_clean.columns:
        sort_cols = ["ts_enter", "part_id"] if "part_id" in df_clean.columns else ["ts_enter"]
        df_clean = df_clean.sort_values(sort_cols, kind="mergesort")

    y = (df_clean["predicted_label"] == "def_front").astype(int)
    groups = df_clean["image_key"].astype(str)

    n_parts = int(mask.sum())
    n_defects = int(y.sum())
    defect_rate = float(n_defects / n_parts) if n_parts > 0 else 0.0

    # Batch summary for reporting
    batches_sorted = sorted(df_clean["batch_id"].astype(str).unique().tolist())
    batch_stats: dict[str, dict[str, Any]] = {}
    for b in batches_sorted:
        b_mask = df_clean["batch_id"].astype(str) == b
        b_n = int(b_mask.sum())
        b_d = int(y.loc[b_mask].sum())
        w_low, w_high = wilson_ci(b_d, b_n)
        batch_stats[b] = {
            "n_parts": b_n,
            "n_defects": b_d,
            "defect_rate": float(b_d / b_n) if b_n > 0 else 0.0,
            "wilson_ci_95": [w_low, w_high],
        }

    cusum_res = run_bernoulli_cusum(y.to_numpy(dtype=int), cusum_params=cusum_params)
    multi_batch = len(batches_sorted) >= 2
    batch_dummy_arr: np.ndarray | None = None
    if multi_batch:
        ref_batch, target_batch = batches_sorted[0], batches_sorted[1]
        batch_contrast = f"{target_batch}_vs_{ref_batch}"
        batch_dummy_arr = (df_clean["batch_id"].astype(str) == target_batch).to_numpy(dtype=float)
    else:
        batch_contrast = "not_applicable"

    confounding_caveat = _confounding_caveat_dict(df_clean, batch_dummy_arr)

    if n_parts < MIN_SAMPLE_PARTS or n_defects < MIN_SAMPLE_DEFECTS:
        return _inconclusive_result(
            reason="insufficient_sample",
            n_input_rows=int(len(df)),
            n_parts=n_parts,
            n_defects=n_defects,
            defect_rate=defect_rate,
            batch_contrast=batch_contrast,
            batch_stats=batch_stats,
            cusum=cusum_res,
            confounding_caveat=confounding_caveat,
        )

    # Check zero-variance on continuous predictors before z-scoring
    design_cols: dict[str, np.ndarray] = {"const": np.ones(n_parts, dtype=float)}
    if multi_batch and batch_dummy_arr is not None:
        if float(np.std(batch_dummy_arr)) == 0.0:
            return _inconclusive_result(
                reason="collinearity_or_zero_variance",
                n_input_rows=int(len(df)),
                n_parts=n_parts,
                n_defects=n_defects,
                defect_rate=defect_rate,
                batch_contrast=batch_contrast,
                batch_stats=batch_stats,
                cusum=cusum_res,
                confounding_caveat=confounding_caveat,
            )
        design_cols["batch"] = batch_dummy_arr

    for ch in CHANNELS:
        raw_vals = df_clean[f"{ch}_mean"].to_numpy(dtype=float)
        mean_v = float(np.mean(raw_vals))
        std_v = float(np.std(raw_vals, ddof=1))
        if not math.isfinite(std_v) or std_v <= 1e-12:
            return _inconclusive_result(
                reason="collinearity_or_zero_variance",
                n_input_rows=int(len(df)),
                n_parts=n_parts,
                n_defects=n_defects,
                defect_rate=defect_rate,
                batch_contrast=batch_contrast,
                batch_stats=batch_stats,
                cusum=cusum_res,
                confounding_caveat=confounding_caveat,
            )
        design_cols[ch] = (raw_vals - mean_v) / std_v

    X = pd.DataFrame(design_cols, index=df_clean.index)
    cond_num = float(np.linalg.cond(X.to_numpy(dtype=float)))
    if not math.isfinite(cond_num) or cond_num > MAX_CONDITION_NUMBER:
        return _inconclusive_result(
            reason="collinearity_or_zero_variance",
            n_input_rows=int(len(df)),
            n_parts=n_parts,
            n_defects=n_defects,
            defect_rate=defect_rate,
            batch_contrast=batch_contrast,
            batch_stats=batch_stats,
            cusum=cusum_res,
            confounding_caveat=confounding_caveat,
        )

    # Fit image_key-clustered logistic regression
    try:
        model = sm.GLM(y, X, family=sm.families.Binomial())
        fit_res = model.fit(cov_type="cluster", cov_kwds={"groups": groups})
    except (np.linalg.LinAlgError, PerfectSeparationError, ValueError, RuntimeError):
        return _inconclusive_result(
            reason="collinearity_or_zero_variance",
            n_input_rows=int(len(df)),
            n_parts=n_parts,
            n_defects=n_defects,
            defect_rate=defect_rate,
            batch_contrast=batch_contrast,
            batch_stats=batch_stats,
            cusum=cusum_res,
            confounding_caveat=confounding_caveat,
        )

    params = fit_res.params
    bse = fit_res.bse
    z_vals = fit_res.tvalues
    p_vals = fit_res.pvalues

    if not (
        np.all(np.isfinite(params.to_numpy(dtype=float)))
        and np.all(np.isfinite(bse.to_numpy(dtype=float)))
        and np.all(bse.to_numpy(dtype=float) > 0.0)
    ):
        return _inconclusive_result(
            reason="collinearity_or_zero_variance",
            n_input_rows=int(len(df)),
            n_parts=n_parts,
            n_defects=n_defects,
            defect_rate=defect_rate,
            batch_contrast=batch_contrast,
            batch_stats=batch_stats,
            cusum=cusum_res,
            confounding_caveat=confounding_caveat,
        )

    newcombe_res: dict[str, Any] | None = None
    batch_result: dict[str, Any] | str = "not_applicable"
    ranked_factors: list[dict[str, Any]] = []

    if multi_batch and "batch" in params.index:
        b_coef = float(params["batch"])
        b_se = float(bse["batch"])
        b_z = float(z_vals["batch"])
        b_p = float(p_vals["batch"])
        b_ci_low = b_coef - WALD_95_Z_CRIT * b_se
        b_ci_high = b_coef + WALD_95_Z_CRIT * b_se
        b_sig = bool(b_ci_low > 0.0 or b_ci_high < 0.0)

        s_ref = batch_stats[batches_sorted[0]]
        s_tgt = batch_stats[batches_sorted[1]]
        newcombe_res = newcombe_two_proportion_ci(
            s_ref["n_defects"], s_ref["n_parts"], s_tgt["n_defects"], s_tgt["n_parts"]
        )
        batch_result = {
            "contrast": batch_contrast,
            "coef": b_coef,
            "odds_ratio": float(math.exp(min(b_coef, 20.0))),
            "clustered_se": b_se,
            "z_stat": b_z,
            "p_value": b_p,
            "ci_95": [float(b_ci_low), float(b_ci_high)],
            "significant": b_sig,
        }
        if b_sig:
            ranked_factors.append(
                {
                    "factor": "material_batch",
                    "term": "batch",
                    "z_stat": b_z,
                    "abs_z": abs(b_z),
                    "p_value": b_p,
                    "p_adjusted": b_p,
                    "coef": b_coef,
                    "ci": [float(b_ci_low), float(b_ci_high)],
                    "multiple_testing": "wald_95_clustered",
                }
            )

    sensor_results: dict[str, dict[str, Any]] = {}
    for ch in CHANNELS:
        s_coef = float(params[ch])
        s_se = float(bse[ch])
        s_z = float(z_vals[ch])
        s_p = float(p_vals[ch])
        s_p_adj = min(1.0, s_p * BONFERRONI_K)
        bonf_low = s_coef - BONFERRONI_Z_CRIT * s_se
        bonf_high = s_coef + BONFERRONI_Z_CRIT * s_se
        s_sig = bool(abs(s_z) > BONFERRONI_Z_CRIT and (bonf_low > 0.0 or bonf_high < 0.0))
        sensor_results[ch] = {
            "coef": s_coef,
            "odds_ratio_per_sd": float(math.exp(min(max(s_coef, -20.0), 20.0))),
            "clustered_se": s_se,
            "z_stat": s_z,
            "p_value": s_p,
            "p_adjusted": s_p_adj,
            "bonferroni_ci": [float(bonf_low), float(bonf_high)],
            "bonferroni_z_crit": BONFERRONI_Z_CRIT,
            "bonferroni_alpha": BONFERRONI_ALPHA,
            "significant": s_sig,
        }
        if s_sig:
            ranked_factors.append(
                {
                    "factor": ch,
                    "term": ch,
                    "z_stat": s_z,
                    "abs_z": abs(s_z),
                    "p_value": s_p,
                    "p_adjusted": s_p_adj,
                    "coef": s_coef,
                    "ci": [float(bonf_low), float(bonf_high)],
                    "multiple_testing": f"bonferroni_k={BONFERRONI_K}",
                }
            )

    ranked_factors.sort(key=lambda item: (item["p_adjusted"], -item["abs_z"]))

    if ranked_factors:
        status = "cause_ranked"
        top_ranked_factor = ranked_factors[0]["factor"]
    else:
        status = "normal_variation"
        top_ranked_factor = "normal_variation"

    return {
        "status": status,
        "reason": status,
        "top_ranked_factor": top_ranked_factor,
        "n_input_rows": int(len(df)),
        "n_parts": n_parts,
        "n_defects": n_defects,
        "defect_rate": defect_rate,
        "n_image_clusters": int(groups.nunique()),
        "condition_number": cond_num,
        "batch_contrast": batch_contrast,
        "batch_model": batch_result,
        "batch_stats": batch_stats,
        "newcombe_ci": newcombe_res,
        "sensors": sensor_results,
        "ranked_factors": ranked_factors,
        "cusum": cusum_res,
        "confounding_caveat": confounding_caveat,
    }
