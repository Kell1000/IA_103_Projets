"""S03 — Quartiles, Percentiles and Outliers (solution).

Mathematical reasoning
----------------------
Linear interpolation: sorted s, h = (n-1)p/100, lo = ⌊h⌋,
P = s[lo] + (h - lo)(s[lo+1] - s[lo]). It is NumPy's default ("linear").

Taxi data: Q1 = 11, Q3 = 16, IQR = 5 → fences [3.5, 23.5] → 95 is an outlier.
Check: GPS coordinates, pickup/drop-off times, distance; it may be a real
airport trip in traffic, or the meter left running. Don't delete blindly.
mean ≈ 19.5, std ≈ 23.0 → 3-sigma rule interval [-49.6, 88.5]: 95 is
(just) flagged, but the interval is absurd (negative minutes!) because the
outlier inflated the std. Add two more long trips (90, 92): mean = 29,
std ≈ 33 → interval [-70, 128] → NOTHING is flagged (masking effect), while
Tukey's fences [-0.5, 31.5] still flag all three.
Quartiles only depend on the middle of the data: up to 25 % of points can be
corrupted before Q1/Q3 move arbitrarily (breakdown point 25 %).

[1,2,3,4,5,6]: NumPy Q1 = 2.25 (interpolation); "median of lower half"
[1,2,3] = 2. Both are valid conventions — always state the method.

Challenge (online_retail.csv): ≈ 10.8 % of the 541 909 rows are flagged and
≈ 2 % have negative quantities. Negative values are returns/cancellations: a
different population to analyse separately, not "outliers" to delete.

Complexity
----------
O(n log n) for the sort, then O(1) per percentile.

Edge cases
----------
p = 0 → min, p = 100 → max; one value → that value; IQR = 0 → every value
different from Q1 is flagged: Tukey is not meaningful on heavily tied data.
"""

from __future__ import annotations

import math
from pathlib import Path


def percentile(xs: list[float], p: float) -> float:
    if not xs:
        raise ValueError("empty data")
    if not 0 <= p <= 100:
        raise ValueError("p must be in [0, 100]")
    s = sorted(xs)
    h = (len(s) - 1) * p / 100
    lo = math.floor(h)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (h - lo) * (s[hi] - s[lo])


def five_number_summary(xs: list[float]) -> tuple[float, float, float, float, float]:
    return tuple(percentile(xs, p) for p in (0, 25, 50, 75, 100))  # type: ignore[return-value]


def tukey_fences(xs: list[float], k: float = 1.5) -> tuple[float, float]:
    q1, q3 = percentile(xs, 25), percentile(xs, 75)
    iqr = q3 - q1
    return q1 - k * iqr, q3 + k * iqr


def tukey_outliers(xs: list[float], k: float = 1.5) -> list[float]:
    lo, hi = tukey_fences(xs, k)
    return [x for x in xs if x < lo or x > hi]


def sigma_outliers(xs: list[float], z: float = 3.0) -> list[float]:
    m = sum(xs) / len(xs)
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return [x for x in xs if abs(x - m) > z * s]


TRIPS = [7, 9, 10, 11, 12, 12, 13, 14, 15, 16, 18, 21, 95]


def retail_quantity_outliers() -> tuple[int, int, float]:
    """Challenge: (n rows, n outliers, share of negative quantities)."""
    import pandas as pd
    repo = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
    q = pd.read_csv(repo / "Projets_M104/ayoub_yassine/online_retail.csv",
                    usecols=["Quantity"])["Quantity"]
    q1, q3 = q.quantile([0.25, 0.75])
    out = ((q < q1 - 1.5 * (q3 - q1)) | (q > q3 + 1.5 * (q3 - q1))).sum()
    return len(q), int(out), float((q < 0).mean())


def check() -> None:
    import numpy as np
    assert percentile([1, 2, 3, 4], 25) == 1.75
    rng = np.random.default_rng(0)
    for n in (1, 2, 5, 50):
        data = rng.normal(size=n).tolist()
        for p in (0, 10, 25, 50, 75, 99, 100):
            assert math.isclose(percentile(data, p), float(np.percentile(data, p)),
                                rel_tol=1e-12, abs_tol=1e-12)
    assert five_number_summary(TRIPS) == (7, 11, 13, 16, 95)
    assert tukey_fences(TRIPS) == (3.5, 23.5) and tukey_outliers(TRIPS) == [95]
    assert sigma_outliers(TRIPS) == [95]
    masked = TRIPS + [90, 92]                  # two big outliers inflate the std
    assert sigma_outliers(masked) == [] and set(tukey_outliers(masked)) == {90, 92, 95}
    assert percentile([1, 2, 3, 4, 5, 6], 25) == 2.25
    assert tukey_outliers([5, 5, 5, 5, 6]) == [6]      # IQR = 0 edge case


if __name__ == "__main__":
    check()
    print("S03: all checks passed")
