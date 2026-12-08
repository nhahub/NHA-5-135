"""Deterministic clustered LogReg & S8-calibrated Bernoulli CUSUM scorer (REV-04)."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm

from aws_capstone_project.config import SENSOR_CHANNELS

# Frozen S8-calibrated Bernoulli CUSUM parameters for 0.10 -> 0.18 shift (<2% FAR on 1,000 parts)
FROZEN_CUSUM_P0 = 0.10
FROZEN_CUSUM_K = 0.1365
FROZEN_CUSUM_H = 5.20
BONFERRONI_Z_ALPHA_3 = 2.39398  # Two-sided z for alpha = 0.05 / 3 = 0.0167


def newcombe_diff_ci(k1: int, n1: int, k2: int, n2: int, z: float = 1.95996) -> tuple[float, float]:
    """Return 95% Newcombe score confidence interval for (p2 - p1)."""
    def wilson(k: int, n: int) -> tuple[float, float]:
        p = k / n
        denom = 1.0 + z * z / n
        center = (p + z * z / (2.0 * n)) / denom
        half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
        return max(0.0, center - half), min(1.0, center + half)

    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    low = (p2 - p1) - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    high = (p2 - p1) + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    return float(low), float(high)


def bernoulli_cusum(
    defects: list[int] | np.ndarray,
    p0: float = FROZEN_CUSUM_P0,
    k: float = FROZEN_CUSUM_K,
    h: float = FROZEN_CUSUM_H,
) -> dict[str, Any]:
    """Run frozen upper Bernoulli CUSUM S_t = max(0, S_{t-1} + x_t - k)."""
    s = 0.0
    max_s = 0.0
    alarm_index: int | None = None
    for idx, x in enumerate(defects):
        s = max(0.0, s + float(x) - k)
        if s > max_s:
            max_s = s
        if alarm_index is None and s >= h:
            alarm_index = idx + 1
    return {
        "p0": p0,
        "k": k,
        "h": h,
        "max_cusum": round(max_s, 4),
        "alarm_triggered": alarm_index is not None,
        "alarm_part_index": alarm_index,
    }


def score_hypotheses(df: pd.DataFrame) -> dict[str, Any]:
    """Run image_key-clustered LogReg (Bonferroni k=3) and frozen CUSUM on as_of data."""
    n_parts = int(len(df))
    n_defects = int(df["defect"].sum()) if n_parts > 0 else 0
    cusum_res = bernoulli_cusum(df["defect"].to_numpy() if n_parts else np.array([]))

    if n_parts < 200 or n_defects < 20:
        return {
            "status": "inconclusive",
            "reason": f"Minimum sample guard triggered (n_parts={n_parts}, n_defects={n_defects})",
            "ranked_causes": [],
            "cusum": cusum_res,
            "confounding_note": "Insufficient sample size to separate causes reliably.",
        }

    batches = sorted(df["batch_id"].dropna().unique().tolist())
    has_multi_batch = len(batches) >= 2

    work = df.dropna(subset=[f"{ch}_mean" for ch in SENSOR_CHANNELS] + ["image_key"]).copy()
    design_cols: dict[str, pd.Series] = {}
    if has_multi_batch:
        ref_batch = batches[0]
        design_cols["batch_shift"] = (work["batch_id"] != ref_batch).astype(float)

    for ch in SENSOR_CHANNELS:
        col = work[f"{ch}_mean"].astype(float)
        sd = float(col.std(ddof=1))
        design_cols[ch] = (col - float(col.mean())) / (sd if sd > 1e-12 else 1.0)

    X = sm.add_constant(pd.DataFrame(design_cols, index=work.index), has_constant="add")
    y = work["defect"].astype(float)

    try:
        fit = sm.Logit(y, X).fit(
            disp=False,
            cov_type="cluster",
            cov_kwds={"groups": work["image_key"]},
        )
    except Exception as exc:
        return {
            "status": "inconclusive",
            "reason": f"Logistic model separation or collinearity: {exc}",
            "ranked_causes": [],
            "cusum": cusum_res,
            "confounding_note": "Model did not converge cleanly; collect additional samples.",
        }

    ranked: list[dict[str, Any]] = []
    if has_multi_batch:
        coef = float(fit.params["batch_shift"])
        se = float(fit.bse["batch_shift"])
        ci_low = coef - 1.95996 * se
        ci_high = coef + 1.95996 * se

        g0 = work[work["batch_id"] == batches[0]]
        g1 = work[work["batch_id"] != batches[0]]
        newcombe_lo, newcombe_hi = newcombe_diff_ci(
            int(g0["defect"].sum()),
            len(g0),
            int(g1["defect"].sum()),
            len(g1),
        )
        significant = (ci_low > 0.0) or (ci_high < 0.0)
        if significant:
            ranked.append(
                {
                    "factor": "material_batch",
                    "score": abs(coef / max(se, 1e-9)),
                    "coef": round(coef, 4),
                    "ci_95": [round(ci_low, 4), round(ci_high, 4)],
                    "newcombe_diff_ci_95": [round(newcombe_lo, 4), round(newcombe_hi, 4)],
                    "claim_type": "INFERRED",
                }
            )

    for ch in SENSOR_CHANNELS:
        coef = float(fit.params[ch])
        se = float(fit.bse[ch])
        ci_low = coef - BONFERRONI_Z_ALPHA_3 * se
        ci_high = coef + BONFERRONI_Z_ALPHA_3 * se
        if ci_low > 0.0 or ci_high < 0.0:
            ranked.append(
                {
                    "factor": ch,
                    "score": abs(coef / max(se, 1e-9)),
                    "coef": round(coef, 4),
                    "bonferroni_ci_983": [round(ci_low, 4), round(ci_high, 4)],
                    "claim_type": "INFERRED",
                }
            )

    ranked.sort(key=lambda item: item["score"], reverse=True)
    status = "cause_ranked" if ranked else "normal_variation"
    return {
        "status": status,
        "n_parts": n_parts,
        "n_defects": n_defects,
        "ranked_causes": ranked,
        "cusum": cusum_res,
        "confounding_note": (
            "parts_since_maintenance correlates strongly with batch transitions (r ~ 0.866) "
            "and is excluded from primary regression; classify as HYPOTHESIS-NEEDS-EXPERIMENT."
        ),
    }
