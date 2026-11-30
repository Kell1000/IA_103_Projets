"""P02 — Binary Search and Its Invariants (solution).

Reasoning
---------
Invariant: a[i] < x for i < lo and a[i] >= x for i >= hi. Initially lo = 0,
hi = n (vacuously true). With mid in [lo, hi): if a[mid] < x the invariant
allows lo = mid + 1, else hi = mid. hi - lo strictly decreases, so the loop
ends with lo == hi = first index with a[i] >= x. ⌈log2(10⁶ + 1)⌉ = 20 steps.

count in [lo, hi] = first_index_ge(a, hi_next) - first_index_ge(a, lo) where
"hi_next" is the first index > hi (search for the first a[i] > hi).

Bisection halves the interval each step: L / 2^k ≤ ε ⇔ k ≥ log2(L/ε).
For 0 < y < 1, √y > y, hence the search interval [0, max(1, y)].

Challenge: f(r) = Σ 320/(1+r)^k - 10 000 is decreasing in r; f(0) > 0
(36·320 = 11 520), so bisection on [0, 1] finds r ≈ 0.0079/month
(≈ 9.8 % per year, printed by main).

Complexity
----------
binary search O(log n) time, O(1) space; bisection O(log(L/ε)).

Edge cases
----------
empty list → 0; y < 0 → ValueError.
"""

from __future__ import annotations

import bisect
import random


def first_index_ge(a: list[float], x: float) -> int:
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def first_index_gt(a: list[float], x: float) -> int:
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count_in_range(a: list[float], lo: float, hi: float) -> int:
    return max(0, first_index_gt(a, hi) - first_index_ge(a, lo))


def sqrt_bisect(y: float, eps: float = 1e-12) -> float:
    if y < 0:
        raise ValueError("negative input")
    lo, hi = 0.0, max(1.0, y)
    while hi - lo > eps:
        mid = (lo + hi) / 2
        if mid * mid < y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bisect_root(f, lo: float, hi: float, eps: float = 1e-12) -> float:
    if f(lo) * f(hi) > 0:
        raise ValueError("f must change sign on [lo, hi]")
    while hi - lo > eps:
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def loan_rate(principal: float = 10_000, payment: float = 320, months: int = 36) -> float:
    return bisect_root(lambda r: sum(payment / (1 + r) ** k for k in range(1, months + 1))
                       - principal, 0.0, 1.0)


def check() -> None:
    a = [1, 3, 3, 5, 8]
    assert first_index_ge(a, 3) == 1 and first_index_ge(a, 9) == 5 and first_index_ge([], 1) == 0
    rng = random.Random(0)
    for _ in range(300):
        arr = sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 15)))
        x = rng.randint(-2, 22)
        assert first_index_ge(arr, x) == bisect.bisect_left(arr, x)
        assert first_index_gt(arr, x) == bisect.bisect_right(arr, x)
    scores = sorted(rng.uniform(0, 20) for _ in range(10_000))
    assert count_in_range(scores, 12, 15) == sum(12 <= s <= 15 for s in scores)
    top10 = scores[int(0.9 * len(scores))]
    assert sum(s >= top10 for s in scores) == 1000
    assert abs(sqrt_bisect(2, 1e-10) - 1.41421356237) < 1e-9
    assert sqrt_bisect(0) < 1e-11 and abs(sqrt_bisect(0.25) - 0.5) < 1e-11
    r = loan_rate()
    assert 0.007 < r < 0.008
    assert abs(sum(320 / (1 + r) ** k for k in range(1, 37)) - 10_000) < 1e-6


if __name__ == "__main__":
    check()
    r = loan_rate()
    print(f"loan rate: {r:.5f} per month ≈ {100 * ((1 + r) ** 12 - 1):.1f} % per year")
    print("P02: all checks passed")
