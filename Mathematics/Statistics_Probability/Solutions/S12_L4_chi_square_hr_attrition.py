"""S12 — χ² Test of Independence on HR Attrition (solution).

Mathematical reasoning
----------------------
Under independence P(row i ∩ col j) = P(row i) P(col j), estimated by
(R_i/N)(C_j/N); multiplied by N: E_ij = R_i C_j / N.
χ² = Σ (O - E)²/E measures the total relative gap. With the margins fixed,
in each row the last cell is determined by the others, and the same for each
column: only (r-1)(c-1) cells are free → df.

Department × Attrition (N = 1 470): χ² ≈ 10.80, df = 2, p ≈ 0.0045 → reject
independence at 5 %. All expected counts ≥ 10 (approximation valid).
Standardised residuals: Sales/Yes ≈ +2.37 (more leavers than expected),
R&D/Yes ≈ -1.76 (fewer). HR action: prioritise retention in Sales.
Cramér's V ≈ 0.086: the dependence is real but WEAK.

OverTime × Attrition: χ² ≈ 89.0 (df = 1), p ≈ 4e-21, V ≈ 0.246 —
about 3 times stronger than department: overtime is the stronger signal.

SciPy applies Yates' continuity correction to 2×2 tables by default
(|O - E| - 0.5), which lowers χ² slightly (≈ 87.6); with correction=False
it matches ours exactly.

Complexity
----------
building the table O(N); the test O(r·c).

Edge cases
----------
expected counts < 5 → warning flag returned; zero row/column → expected 0,
the category must be dropped (ValueError here).
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pandas as pd

from special_functions import chi2_sf

REPO = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
DATA = REPO / "Projets_M104" / "hossam" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"


def expected_counts(table) -> np.ndarray:
    o = np.asarray(table, float)
    rows, cols = o.sum(axis=1), o.sum(axis=0)
    if (rows == 0).any() or (cols == 0).any():
        raise ValueError("a row or column total is zero: drop that category")
    return np.outer(rows, cols) / o.sum()


def chi_square(table) -> tuple[float, int, float, bool]:
    """Return (chi2, df, p_value, approximation_ok)."""
    o = np.asarray(table, float)
    e = expected_counts(o)
    chi2 = float(((o - e) ** 2 / e).sum())
    df = (o.shape[0] - 1) * (o.shape[1] - 1)
    return chi2, df, chi2_sf(chi2, df), bool((e >= 5).all())


def std_residuals(table) -> np.ndarray:
    o = np.asarray(table, float)
    e = expected_counts(o)
    return (o - e) / np.sqrt(e)


def cramers_v(table) -> float:
    o = np.asarray(table, float)
    chi2 = chi_square(o)[0]
    return math.sqrt(chi2 / (o.sum() * (min(o.shape) - 1)))


def crosstab(col: str) -> pd.DataFrame:
    df = pd.read_csv(DATA)
    return pd.crosstab(df[col], df["Attrition"])


def check() -> None:
    chi2, df, p, ok = chi_square([[10, 20], [20, 40]])
    assert abs(chi2) < 1e-12 and df == 1 and abs(p - 1) < 1e-12 and ok
    dep = crosstab("Department")
    chi2, df, p, ok = chi_square(dep)
    assert abs(chi2 - 10.796) < 1e-3 and df == 2 and 0.004 < p < 0.005 and ok
    res = pd.DataFrame(std_residuals(dep), index=dep.index, columns=dep.columns)
    assert res.loc["Sales", "Yes"] > 2 and res.loc["Research & Development", "Yes"] < 0
    ot = crosstab("OverTime")
    assert cramers_v(ot) > 2.5 * cramers_v(dep)
    try:
        expected_counts([[0, 0], [1, 2]])
    except ValueError:
        pass
    else:
        raise AssertionError
    try:
        from scipy import stats
        ref = stats.chi2_contingency(dep)
        assert abs(ref.statistic - chi2) < 1e-9 and abs(ref.pvalue - p) < 1e-12
        ref_ot = stats.chi2_contingency(ot, correction=False)
        assert abs(ref_ot.statistic - chi_square(ot)[0]) < 1e-9
        assert stats.chi2_contingency(ot).statistic < ref_ot.statistic   # Yates
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    for col in ("Department", "OverTime"):
        t = crosstab(col)
        chi2, df, p, ok = chi_square(t)
        print(f"{col}: chi2={chi2:.3f} df={df} p={p:.3g} expected≥5={ok} V={cramers_v(t):.3f}")
        print(pd.DataFrame(std_residuals(t), index=t.index, columns=t.columns).round(2))
    print("S12: all checks passed")
