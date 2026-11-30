"""S10 — Simple Linear Regression on the HR Dataset (solution).

Mathematical reasoning
----------------------
∂/∂a Σ(y - a - bx)² = 0 ⇒ ȳ = a + b x̄ (the line passes through the means).
∂/∂b = 0 ⇒ Σ(x - x̄)(y - ȳ) = b Σ(x - x̄)² ⇒ b = cov(x, y)/var(x).
For simple regression R² = r²: both measure the share of variance of y
explained by a linear function of x.

Results (printed by main): b ≈ 467.7 $/month per year of experience,
a ≈ 1 228 $, R² = r² ≈ 0.597, SE(b) ≈ 10.0 → 95 % CI ≈ [448, 487], t ≈ 46.7:
H0 (b = 0) is overwhelmingly rejected. Same a, b as M08 (matrix method).

Prediction at 10 years ≈ 5 905 $. At 45 years ≈ 22 273 $: an extrapolation
outside the data (max 40), and it exceeds the maximum income observed
(19 999 $) — the linear model has no reason to hold there.

Residuals: their std is ≈ 700 $ for < 5 years but ≈ 4 250 $ for > 20 years:
heteroscedasticity (non-constant variance), which makes SE(b) and the CI
unreliable. Modelling log(income) turns multiplicative effects into additive
ones: slope ≈ 0.063 → ≈ +6.5 % income per year (exp(0.063) - 1), and the
residual spreads become comparable (ratio ≈ 1.35 instead of ≈ 6).

Complexity
----------
O(n).

Edge cases
----------
var(x) = 0 → slope undefined (ValueError raised by S09.pearson/cov path).
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pandas as pd

from S09_L3_covariance_correlation import covariance, pearson

REPO = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
DATA = REPO / "Projets_M104" / "hossam" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"


def fit_line(x, y) -> tuple[float, float]:
    vx = covariance(x, x)
    if vx == 0:
        raise ValueError("x is constant: slope undefined")
    b = covariance(x, y) / vx
    a = sum(y) / len(y) - b * sum(x) / len(x)
    return a, b


def regression_report(x, y) -> dict[str, float]:
    x, y = np.asarray(x, float), np.asarray(y, float)
    a, b = fit_line(x.tolist(), y.tolist())
    res = y - (a + b * x)
    ss_res, ss_tot = float(res @ res), float(((y - y.mean()) ** 2).sum())
    se_b = math.sqrt(ss_res / (len(x) - 2)) / math.sqrt(float(((x - x.mean()) ** 2).sum()))
    return {"a": a, "b": b, "r2": 1 - ss_res / ss_tot, "r": pearson(x.tolist(), y.tolist()),
            "se_b": se_b, "ci_low": b - 1.96 * se_b, "ci_high": b + 1.96 * se_b, "t": b / se_b}


def residual_spread(x, y) -> tuple[float, float]:
    x, y = np.asarray(x, float), np.asarray(y, float)
    a, b = fit_line(x.tolist(), y.tolist())
    res = y - (a + b * x)
    return float(res[x < 5].std()), float(res[x > 20].std())


def check() -> None:
    a, b = fit_line([1, 2, 3, 4], [3, 5, 7, 9])
    assert abs(a - 1) < 1e-12 and abs(b - 2) < 1e-12
    df = pd.read_csv(DATA)
    x, y = df["TotalWorkingYears"], df["MonthlyIncome"]
    rep = regression_report(x, y)
    assert abs(rep["r2"] - rep["r"] ** 2) < 1e-10
    assert abs(rep["b"] - 467.66) < 0.01 and abs(rep["a"] - 1227.94) < 0.01
    assert rep["ci_low"] > 0 and rep["t"] > 40
    lo, hi = residual_spread(x, y)
    assert hi > 2.5 * lo                         # heteroscedasticity
    llo, lhi = residual_spread(x, np.log(y))
    assert lhi / llo < hi / lo                   # log transform helps
    try:
        from scipy import stats
        ref = stats.linregress(x, y)
        assert abs(ref.slope - rep["b"]) < 1e-9 and abs(ref.stderr - rep["se_b"]) < 1e-9
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    df = pd.read_csv(DATA)
    x, y = df["TotalWorkingYears"], df["MonthlyIncome"]
    rep = regression_report(x, y)
    print({k: round(v, 3) for k, v in rep.items()})
    print("predictions: 10 y → %.0f, 45 y → %.0f" % (rep["a"] + 10 * rep["b"], rep["a"] + 45 * rep["b"]))
    print("residual std (<5y, >20y): raw", np.round(residual_spread(x, y), 0),
          "| log", np.round(residual_spread(x, np.log(y)), 3))
    a_log, b_log = fit_line(x.tolist(), np.log(y).tolist())
    print("log model slope %.4f → %+.1f %% per year" % (b_log, 100 * (math.exp(b_log) - 1)))
    print("S10: all checks passed")
