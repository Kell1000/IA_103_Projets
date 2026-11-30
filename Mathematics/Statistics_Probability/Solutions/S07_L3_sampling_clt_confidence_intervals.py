"""S07 — Sampling, the CLT and Confidence Intervals (solution).

Mathematical reasoning
----------------------
x̄ = (1/n) Σ X_i with independent X_i ⇒ Var(x̄) = (1/n²) Σ Var X_i = σ²/n,
so SE = σ/√n. The CLT says x̄ is approximately Normal(μ, σ²/n) for large n,
whatever the population. For the exponential (skewness 2) the skewness of x̄
is 2/√n: ≈ 1.41, 0.63, 0.28 for n = 2, 10, 50 → the distribution of the mean
becomes symmetric.

Coverage (printed by main, 2 000 repetitions): with z = 1.96 the interval
contains μ ≈ 93 % of the time for n = 100 (close to 95 %; the remaining gap
comes from the skewness) but only ≈ 81 % for n = 5: s is a noisy, often too
small estimate of σ and x̄ is far from normal. The t quantile (2.776 for 4 df)
widens the interval: ≈ 90 % — better, still below 95 % because t assumes
normal data. For small skewed samples, consider the bootstrap or a transform.

Sample size: σ = 12 ⇒ n ≥ (1.96·12/0.5)² ≈ 2 212.9 → 2 213 trips.

(b) is correct. μ is fixed, not random: once computed, a given interval
contains it or not. The 95 % describes the procedure over repeated samples.

Complexity
----------
R×n random draws: O(R n) time and memory (vectorised in NumPy).

Edge cases
----------
n < 2 → ValueError; confidence must be in (0, 1); time series violate
independence and make SE = s/√n too optimistic.
"""

from __future__ import annotations

import math

import numpy as np

from special_functions import normal_ppf, t_sf

MU = 12.0


def skewness(x: np.ndarray) -> float:
    z = (x - x.mean()) / x.std()
    return float((z ** 3).mean())


def clt_table(seed: int = 0, reps: int = 5000) -> dict[int, tuple[float, float, float]]:
    rng = np.random.default_rng(seed)
    out = {}
    for n in (2, 10, 50):
        means = rng.exponential(MU, size=(reps, n)).mean(axis=1)
        out[n] = (float(means.mean()), float(means.std()), skewness(means))
    return out


def t_ppf(p: float, df: float) -> float:
    """Quantile of Student's t by bisection on t_sf."""
    lo, hi = -1e3, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - t_sf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def mean_ci(xs, confidence: float = 0.95, use_t: bool = False) -> tuple[float, float]:
    x = np.asarray(xs, dtype=float)
    n = len(x)
    if n < 2:
        raise ValueError("need at least 2 observations")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be in (0, 1)")
    q = (1 + confidence) / 2
    crit = t_ppf(q, n - 1) if use_t else normal_ppf(q)
    half = crit * x.std(ddof=1) / math.sqrt(n)
    return float(x.mean() - half), float(x.mean() + half)


def coverage(n: int, use_t: bool = False, reps: int = 2000, seed: int = 1) -> float:
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(reps):
        lo, hi = mean_ci(rng.exponential(MU, size=n), use_t=use_t)
        hits += lo <= MU <= hi
    return hits / reps


def bootstrap_ci(xs, b: int = 5000, seed: int = 0) -> tuple[float, float]:
    x = np.asarray(xs, float)
    rng = np.random.default_rng(seed)
    means = rng.choice(x, size=(b, len(x)), replace=True).mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return float(lo), float(hi)


def required_n(sigma: float, margin: float, confidence: float = 0.95) -> int:
    z = normal_ppf((1 + confidence) / 2)
    return math.ceil((z * sigma / margin) ** 2)


def check() -> None:
    lo, hi = mean_ci([10, 12, 14, 11, 13])
    assert abs(lo - 10.614) < 1e-3 and abs(hi - 13.386) < 1e-3
    table = clt_table()
    for n, (m, s, sk) in table.items():
        assert abs(m - MU) < 0.3 and abs(s - MU / math.sqrt(n)) / (MU / math.sqrt(n)) < 0.05
        assert abs(sk - 2 / math.sqrt(n)) < 0.25
    assert table[2][2] > table[10][2] > table[50][2]
    assert abs(t_ppf(0.975, 4) - 2.776445) < 1e-5
    c5, c5t, c100 = coverage(5), coverage(5, use_t=True), coverage(100)
    assert c5 < 0.9 and c5 < c5t and abs(c100 - 0.95) < 0.02
    assert required_n(12, 0.5) == 2213
    rng = np.random.default_rng(7)
    sample = rng.exponential(MU, size=30)
    blo, bhi = bootstrap_ci(sample)
    assert blo < sample.mean() < bhi


if __name__ == "__main__":
    check()
    for n, (m, s, sk) in clt_table().items():
        print(f"n={n:3d}: mean of means={m:.2f}  sd={s:.2f} (σ/√n={MU / math.sqrt(n):.2f})  skew={sk:.2f}")
    print("coverage z n=5: %.3f | t n=5: %.3f | z n=100: %.3f" % (coverage(5), coverage(5, True), coverage(100)))
    print("S07: all checks passed")
