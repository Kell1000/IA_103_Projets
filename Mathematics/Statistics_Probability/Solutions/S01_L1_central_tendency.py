"""S01 — Mean, Median, Mode (solution).

Mathematical reasoning
----------------------
f(c) = Σ(x_i - c)² → f'(c) = -2 Σ(x_i - c) = 0 ⇔ c = mean. Squares give a
huge weight to far values, so one extreme value pulls the mean.
g(c) = Σ|x_i - c| decreases while more points are on the right of c than on
the left: minimum when half the points are on each side ⇔ c = median.
Moving an extreme value further does not change the median.

Salaries: mean = 45.8/9 ≈ 5.09 k€, median = 2.6 k€, mode = 2.3 k€.
"Average 5 k€" is technically true but misleading: 8 of 9 employees earn
≤ 3.2 k€. For skewed data publish the median.
Founder ×2 (50 k€): the mean rises to ≈ 7.87 k€; median and mode unchanged.

Equal: [1, 2, 2, 3]. All different: [1, 1, 2, 6] → mode 1, median 1.5, mean 2.5.

Complexity
----------
mean O(n); median O(n log n) (sort), O(n) with quickselect; modes O(n).

Edge cases
----------
empty → ValueError; all values distinct → every value is a mode (we return
them all — many libraries return the first one).
"""

from __future__ import annotations

import random
from collections import Counter


def mean(xs: list[float]) -> float:
    if not xs:
        raise ValueError("mean of empty data")
    return sum(xs) / len(xs)


def median(xs: list[float]) -> float:
    if not xs:
        raise ValueError("median of empty data")
    s = sorted(xs)
    n, mid = len(s), len(s) // 2
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2


def modes(xs: list[float]) -> list[float]:
    if not xs:
        raise ValueError("mode of empty data")
    counts = Counter(xs)
    top = max(counts.values())
    return sorted(v for v, c in counts.items() if c == top)


def quickselect(xs: list[float], k: int, rng: random.Random | None = None) -> float:
    """k-th smallest element (0-based), O(n) on average."""
    rng = rng or random.Random(0)
    items = list(xs)
    while True:
        pivot = rng.choice(items)
        lows = [x for x in items if x < pivot]
        pivots = [x for x in items if x == pivot]
        if k < len(lows):
            items = lows
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            k -= len(lows) + len(pivots)
            items = [x for x in items if x > pivot]


def median_quickselect(xs: list[float]) -> float:
    n = len(xs)
    if n % 2:
        return quickselect(xs, n // 2)
    return (quickselect(xs, n // 2 - 1) + quickselect(xs, n // 2)) / 2


SALARIES = [2.1, 2.3, 2.3, 2.5, 2.6, 2.8, 3.0, 3.2, 25.0]


def check() -> None:
    assert median([3, 1, 2, 4]) == 2.5 and modes([1, 2, 2, 3, 3]) == [2, 3]
    assert abs(mean(SALARIES) - 5.0889) < 1e-3
    assert median(SALARIES) == 2.6 and modes(SALARIES) == [2.3]
    doubled = SALARIES[:-1] + [50.0]
    assert median(doubled) == 2.6 and modes(doubled) == [2.3]
    assert abs(mean(doubled) - 7.8667) < 1e-3
    assert mean([1, 2, 2, 3]) == median([1, 2, 2, 3]) == modes([1, 2, 2, 3])[0] == 2
    assert (modes([1, 1, 2, 6]), median([1, 1, 2, 6]), mean([1, 1, 2, 6])) == ([1], 1.5, 2.5)
    assert modes([5]) == [5] and median([5]) == 5
    rng = random.Random(42)
    for n in (1, 2, 7, 100):
        data = [rng.randint(0, 50) for _ in range(n)]
        assert median_quickselect(data) == median(data)
    try:
        mean([])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("S01: all checks passed")
