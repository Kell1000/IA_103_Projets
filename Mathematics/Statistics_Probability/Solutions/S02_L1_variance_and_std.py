"""S02 — Range, Variance and Standard Deviation (solution).

Mathematical reasoning
----------------------
x̄ minimises c ↦ Σ(x_i - c)² (S01), so Σ(x_i - x̄)² ≤ Σ(x_i - μ)²: deviations
from the sample mean underestimate the spread. On average
E[Σ(x_i - x̄)²] = (n - 1)σ², hence the unbiased estimator s² = Σ(x_i - x̄)²/(n-1).

Buses: same mean 10, but range 2 vs 18 and std ≈ 0.82 vs ≈ 6.95 min (sample).
Take line A: it is predictable; with B you can wait 19 minutes.

Simulation (die, n = 5): mean of the /n estimates ≈ 0.8·σ² ≈ 2.33,
mean of the /(n-1) estimates ≈ σ² ≈ 2.92.

Shortcut formula: E[X²] and E[X]² are ≈ 1e18; their difference (22.5) is
below the precision of doubles at that magnitude (spacing 128) → garbage
(often a multiple of 128, or even negative). Welford never forms huge squares.

Merging (challenge, Chan et al.): for chunks (n_a, mean_a, M2_a) and
(n_b, mean_b, M2_b): δ = mean_b - mean_a, n = n_a + n_b,
mean = mean_a + δ n_b / n, M2 = M2_a + M2_b + δ² n_a n_b / n.

Complexity
----------
two-pass: O(n) time, needs the data twice; Welford: O(n) time, O(1) memory,
single pass (works on streams).

Edge cases
----------
n = 1 → sample variance undefined (ValueError), population variance 0;
constant data → 0.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


def data_range(xs: list[float]) -> float:
    return max(xs) - min(xs)


def variance(xs: list[float], sample: bool = True) -> float:
    n = len(xs)
    if n - int(sample) <= 0:
        raise ValueError("not enough data")
    m = sum(xs) / n
    return sum((x - m) ** 2 for x in xs) / (n - int(sample))


def std(xs: list[float], sample: bool = True) -> float:
    return math.sqrt(variance(xs, sample))


def variance_shortcut(xs: list[float]) -> float:
    n = len(xs)
    return sum(x * x for x in xs) / n - (sum(xs) / n) ** 2


@dataclass
class Welford:
    n: int = 0
    mean: float = 0.0
    m2: float = 0.0

    def add(self, x: float) -> None:
        self.n += 1
        d = x - self.mean
        self.mean += d / self.n
        self.m2 += d * (x - self.mean)

    def variance(self, sample: bool = True) -> float:
        return self.m2 / (self.n - int(sample))

    def merge(self, other: "Welford") -> "Welford":
        n = self.n + other.n
        if n == 0:
            return Welford()
        d = other.mean - self.mean
        return Welford(n, self.mean + d * other.n / n,
                       self.m2 + other.m2 + d * d * self.n * other.n / n)


def bias_simulation(trials: int = 10_000, n: int = 5, seed: int = 0) -> tuple[float, float]:
    rng = random.Random(seed)
    biased = unbiased = 0.0
    for _ in range(trials):
        s = [rng.randint(1, 6) for _ in range(n)]
        biased += variance(s, sample=False)
        unbiased += variance(s, sample=True)
    return biased / trials, unbiased / trials


def check() -> None:
    d = [2, 4, 4, 4, 5, 5, 7, 9]
    assert variance(d, sample=False) == 4.0 and std(d, sample=False) == 2.0
    a, b = [9, 10, 11, 10, 10, 9, 11], [2, 18, 10, 1, 19, 10, 10]
    assert sum(a) / 7 == sum(b) / 7 == 10
    assert data_range(a) == 2 and data_range(b) == 18 and std(b) > 8 * std(a)
    biased, unbiased = bias_simulation()
    sigma2 = 35 / 12
    assert abs(unbiased - sigma2) < 0.1 and abs(biased - 0.8 * sigma2) < 0.1
    big = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]
    assert abs(variance_shortcut(big) - 22.5) > 1          # the trap
    w = Welford()
    for x in big:
        w.add(x)
    assert abs(w.variance(sample=False) - 22.5) < 1e-6
    w1, w2 = Welford(), Welford()
    rng = random.Random(1)
    data = [rng.gauss(50, 10) for _ in range(1000)]
    for x in data[:300]:
        w1.add(x)
    for x in data[300:]:
        w2.add(x)
    merged = w1.merge(w2)
    assert abs(merged.variance() - variance(data)) < 1e-8
    assert variance([3, 3, 3]) == 0 and variance([7], sample=False) == 0
    try:
        variance([7])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("shortcut formula on big numbers:", variance_shortcut([1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]))
    print("S02: all checks passed")
