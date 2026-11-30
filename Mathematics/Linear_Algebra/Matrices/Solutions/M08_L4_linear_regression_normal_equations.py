"""M08 — Linear Regression With Matrices, HR dataset (solution).

Mathematical reasoning
----------------------
We want β minimising ||y - Xβ||². The residual must be orthogonal to the
column space of X (projection, V05): Xᵀ(y - Xβ) = 0 ⇔ XᵀX β = Xᵀy.
XᵀX (p×p) is invertible ⇔ rank(X) = p ⇔ columns independent.

The column of ones lets the model have an intercept β0 (value when every
feature is 0); without it the line is forced through the origin.

Results on the 1 470 employees (printed by main):
* income ≈ 1 228 + 468 · TotalWorkingYears                   R² ≈ 0.60
  → +468 $/month per year of experience; β0 = predicted income at 0 years.
* adding JobLevel: ≈ -1 836 + 3 788 · JobLevel + 46 · Years   R² ≈ 0.91
  → experience mostly mattered *through* job level (they are correlated):
  at fixed level, one more year adds only ≈ 46 $.
* adding YearsAtCompany and Age: R² ≈ 0.906 (no gain), but cond(XᵀX) jumps
  from ≈ 1e3 to ≈ 4e4: correlated features make coefficients unstable.
* TotalWorkingMonths = 12·Years: X loses full rank, XᵀX is singular
  (cond ≈ 1e16+) — solve() either raises LinAlgError or returns huge,
  meaningless coefficients. np.linalg.lstsq (SVD based) still returns the
  minimum-norm solution. Ridge (XᵀX + λI) is always invertible for λ > 0.

Complexity
----------
XᵀX: O(n p²); solve: O(p³). With n ≫ p, forming XᵀX dominates.

Edge cases
----------
collinear / constant columns → singular; p > n → rank ≤ n < p → singular.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

REPO = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
DATA = REPO / "Projets_M104" / "hossam" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"


def design_matrix(df: pd.DataFrame, cols: list[str]) -> np.ndarray:
    return np.column_stack([np.ones(len(df))] + [df[c].to_numpy(float) for c in cols])


def fit_normal_equations(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    return np.linalg.solve(x.T @ x, x.T @ y)


def fit_ridge(x: np.ndarray, y: np.ndarray, lam: float) -> np.ndarray:
    p = x.shape[1]
    penalty = lam * np.eye(p)
    penalty[0, 0] = 0.0  # do not penalise the intercept
    return np.linalg.solve(x.T @ x + penalty, x.T @ y)


def r_squared(y: np.ndarray, y_hat: np.ndarray) -> float:
    ss_res = float(((y - y_hat) ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    return 1 - ss_res / ss_tot


MODELS = {
    "experience": ["TotalWorkingYears"],
    "+ level": ["JobLevel", "TotalWorkingYears"],
    "+ age, tenure": ["JobLevel", "TotalWorkingYears", "YearsAtCompany", "Age"],
}


def report(df: pd.DataFrame) -> dict[str, tuple[np.ndarray, float, float]]:
    y = df["MonthlyIncome"].to_numpy(float)
    out = {}
    for name, cols in MODELS.items():
        x = design_matrix(df, cols)
        beta = fit_normal_equations(x, y)
        out[name] = (beta, r_squared(y, x @ beta), float(np.linalg.cond(x.T @ x)))
    return out


def check() -> None:
    x = np.array([[1, 0], [1, 1], [1, 2]], float)
    y = np.array([1, 3, 5], float)
    beta = fit_normal_equations(x, y)
    assert np.allclose(beta, [1, 2]) and np.isclose(r_squared(y, x @ beta), 1)
    df = pd.read_csv(DATA)
    res = report(df)
    assert 0.55 < res["experience"][1] < 0.65
    assert res["+ level"][1] > 0.9
    assert res["+ age, tenure"][1] - res["+ level"][1] < 0.01
    assert res["+ age, tenure"][2] > 10 * res["+ level"][2]
    y = df["MonthlyIncome"].to_numpy(float)
    xs = design_matrix(df, ["TotalWorkingYears"])
    assert np.allclose(fit_normal_equations(xs, y), np.linalg.lstsq(xs, y, rcond=None)[0])
    # collinear column: X is rank-deficient
    df = df.assign(TotalWorkingMonths=12 * df["TotalWorkingYears"])
    xc = design_matrix(df, ["TotalWorkingYears", "TotalWorkingMonths"])
    assert np.linalg.matrix_rank(xc) == 2 < xc.shape[1]
    beta_ls = np.linalg.lstsq(xc, y, rcond=None)[0]
    beta_r = fit_ridge(xc, y, lam=1.0)
    assert np.isclose(r_squared(y, xc @ beta_ls), res["experience"][1])
    assert np.isclose(r_squared(y, xc @ beta_r), res["experience"][1], atol=1e-4)


if __name__ == "__main__":
    check()
    for name, (beta, r2, cond) in report(pd.read_csv(DATA)).items():
        print(f"{name:15s} β = {np.round(beta, 2)}  R² = {r2:.3f}  cond(XᵀX) = {cond:.1e}")
    print("M08: all checks passed")
