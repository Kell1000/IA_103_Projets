"""S11 — Full Pipeline: Glucose of Diabetic vs Non-Diabetic Patients (solution).

Mathematical reasoning
----------------------
H0: μ_glucose(diabetic) = μ_glucose(non-diabetic); H1: they differ.

Data quality
* 18 rows have Glucose = 0 (impossible). For a test on glucose itself,
  imputing the median would invent values and shrink the variance: remove them.
* 1 990 of the 2 768 rows are exact duplicates once the Id column is ignored:
  the file looks like the 768-row Pima dataset replicated (778 unique rows). The means
  barely move, but the t statistic grows like √n: t ≈ 28.2 with duplicates vs
  ≈ 14.8 without, and the CI is artificially narrow. Duplicates violate the
  independence assumption and make results look more certain than they are.

Results after cleaning (printed by main): diabetic ≈ 142.3 mg/dL (n = 270),
non-diabetic ≈ 111.1 mg/dL (n = 503); difference ≈ 31 mg/dL,
95 % CI ≈ [27, 35]; p ≈ 1e-41; Cohen's d ≈ 1.17 (large).

For a doctor: "Patients with diabetes have, on average, a fasting glucose
about 31 mg/dL higher than patients without diabetes (between 27 and 35 with
95 % confidence). This difference is large and very unlikely to be due to
chance. Glucose alone, however, does not separate the groups perfectly: the
two distributions overlap."

Complexity
----------
O(n) for every step except duplicate detection (hashing, O(n) average).

Edge cases
----------
zeros as missing values, duplicates, unequal variances (→ Welch).
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pandas as pd

from S03_L2_quartiles_percentiles_outliers import five_number_summary
from S07_L3_sampling_clt_confidence_intervals import t_ppf
from S08_L3_hypothesis_testing import cohens_d, welch_p, welch_t

REPO = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
DATA = REPO / "Projets_M104" / "hafsa_khadija" / "Healthcare-Diabetes.csv"


def load(dedupe: bool) -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df = df[df["Glucose"] > 0]
    if dedupe:
        df = df.drop(columns="Id").drop_duplicates()
    return df


def groups(df: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    return (df.loc[df["Outcome"] == 1, "Glucose"].to_numpy(float),
            df.loc[df["Outcome"] == 0, "Glucose"].to_numpy(float))


def diff_ci(a: np.ndarray, b: np.ndarray, confidence: float = 0.95) -> tuple[float, float]:
    _, df = welch_t(a, b)
    se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    d = a.mean() - b.mean()
    crit = t_ppf((1 + confidence) / 2, df)
    return d - crit * se, d + crit * se


def analysis(dedupe: bool) -> dict[str, float]:
    a, b = groups(load(dedupe))
    t, df = welch_t(a, b)
    lo, hi = diff_ci(a, b)
    return {"n_diab": len(a), "n_non": len(b), "mean_diab": a.mean(), "mean_non": b.mean(),
            "t": t, "df": df, "p": welch_p(a, b), "ci_low": lo, "ci_high": hi,
            "cohen_d": -cohens_d(a, b)}


def check() -> None:
    raw = pd.read_csv(DATA)
    assert (raw["Glucose"] == 0).sum() == 18
    assert raw.drop(columns="Id").duplicated().sum() == 1990
    with_dup, clean = analysis(False), analysis(True)
    assert clean["n_diab"] + clean["n_non"] == 773
    assert abs(with_dup["mean_diab"] - clean["mean_diab"]) < 1
    assert with_dup["t"] > 1.8 * clean["t"]
    assert 27 < clean["ci_low"] < clean["ci_high"] < 36
    assert clean["p"] < 1e-30 and clean["cohen_d"] > 1
    a, _ = groups(load(True))
    assert five_number_summary(a.tolist())[0] > 0


if __name__ == "__main__":
    check()
    for label, dedupe in (("with duplicates", False), ("deduplicated", True)):
        r = analysis(dedupe)
        print(f"{label:16s}: " + ", ".join(f"{k}={v:.4g}" for k, v in r.items()))
    a, b = groups(load(True))
    print("five-number summary diabetic:", five_number_summary(a.tolist()))
    print("five-number summary non-diabetic:", five_number_summary(b.tolist()))
    print("S11: all checks passed")
