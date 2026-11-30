"""S06 — Random Variables and Probability Distributions (solution).

Mathematical reasoning
----------------------
X ~ Binomial(n, p) is the sum of n independent Bernoulli(p) variables X_i.
Linearity of expectation: E[X] = Σ E[X_i] = np. Independence:
Var X = Σ Var X_i = np(1 - p). No combinatorial sums needed.

A/B test: n = 400, p = 0.025 → np = 10, sd = sqrt(9.75) ≈ 3.12.
P(X ≥ 15): exact ≈ 0.0808, Poisson(10) ≈ 0.0835, normal with continuity
correction ≈ 0.0748 (values printed by main). Poisson is better: p is small,
the distribution is right-skewed, and the symmetric normal underestimates
the right tail.

Calls: Poisson(4) (events independent, constant rate). P(0) = e^-4 ≈ 0.0183,
P(X > 8) ≈ 0.0214.

Heights: P(X > 186) = P(Z > 2) ≈ 2.3 %; P(162 < X < 178) = P(|Z| < 1) ≈ 68.3 %.

Complexity
----------
One pmf value O(1) with lgamma; full table O(n).

Edge cases
----------
k outside [0, n] → 0; p ∈ {0, 1} handled without log(0); sigma ≤ 0 → ValueError.
"""

from __future__ import annotations

import math

from special_functions import normal_cdf


def binomial_pmf(k: int, n: int, p: float) -> float:
    if k < 0 or k > n:
        return 0.0
    if p in (0.0, 1.0):
        return float(k == (n if p == 1.0 else 0))
    log = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
           + k * math.log(p) + (n - k) * math.log1p(-p))
    return math.exp(log)


def poisson_pmf(k: int, lam: float) -> float:
    if k < 0:
        return 0.0
    return math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1)) if lam > 0 else float(k == 0)


def normal_pdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    if sigma <= 0:
        raise ValueError("sigma must be positive")
    return math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2 * math.pi))


def expectation(dist: dict[float, float]) -> float:
    return sum(x * p for x, p in dist.items())


def variance(dist: dict[float, float]) -> float:
    m = expectation(dist)
    return sum((x - m) ** 2 * p for x, p in dist.items())


def ab_tail(n: int = 400, p: float = 0.025, k: int = 15) -> dict[str, float]:
    exact = 1 - sum(binomial_pmf(i, n, p) for i in range(k))
    lam = n * p
    pois = 1 - sum(poisson_pmf(i, lam) for i in range(k))
    sd = math.sqrt(n * p * (1 - p))
    norm = 1 - normal_cdf((k - 0.5 - lam) / sd)
    return {"exact": exact, "poisson": pois, "normal": norm}


def check() -> None:
    assert binomial_pmf(2, 4, 0.5) == 0.375
    assert abs(poisson_pmf(0, 4) - 0.0183156) < 1e-6
    b = {k: binomial_pmf(k, 10, 0.3) for k in range(11)}
    assert abs(sum(b.values()) - 1) < 1e-12
    assert abs(expectation(b) - 3) < 1e-12 and abs(variance(b) - 2.1) < 1e-12
    t = ab_tail()
    assert abs(t["poisson"] - t["exact"]) < abs(t["normal"] - t["exact"])
    assert 0.07 < t["exact"] < 0.09
    assert abs(1 - sum(poisson_pmf(k, 4) for k in range(9)) - 0.021363) < 1e-5
    assert abs((1 - normal_cdf(186, 170, 8)) - 0.02275) < 1e-5
    assert abs(normal_cdf(178, 170, 8) - normal_cdf(162, 170, 8) - 0.6827) < 1e-4
    assert binomial_pmf(11, 10, 0.3) == 0 and binomial_pmf(0, 5, 0.0) == 1
    assert binomial_pmf(5000, 10_000, 0.5) > 0       # no overflow
    assert abs(normal_pdf(0) - 1 / math.sqrt(2 * math.pi)) < 1e-15
    try:
        from scipy import stats
        assert abs(t["exact"] - stats.binom.sf(14, 400, 0.025)) < 1e-12
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    print({k: round(v, 4) for k, v in ab_tail().items()})
    print("S06: all checks passed")
