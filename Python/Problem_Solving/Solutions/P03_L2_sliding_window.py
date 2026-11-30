"""P03 — Sliding Window (solution).

Reasoning
---------
There are n - k + 1 windows. Re-summing each costs O(k) → O(n k). Two
consecutive windows share k - 1 values: s_{i+1} = s_i + x_{i+k} - x_i → O(n).

Sliding max with a deque of indices whose values are decreasing: when a new
value arrives, every smaller value before it can never be a window maximum
again, so it is popped. Each index is pushed once and popped at most once →
O(n) total (amortised), despite the inner while loop.

AirQuality challenge: 1 683 of 9 357 CO(GT) values are -200 (missing).
rolling(k).mean() returns NaN for any window containing a NaN unless
min_periods is set; a naive average with -200 would be badly wrong.

Complexity
----------
moving average O(n); max window sum O(n); sliding max O(n) time, O(k) space;
longest streak O(n).

Edge cases
----------
k > n → [] ; k ≤ 0 → ValueError; k = 1 → the values themselves.
"""

from __future__ import annotations

from collections import deque
from pathlib import Path


def _check_k(k: int) -> None:
    if k <= 0:
        raise ValueError("window size must be positive")


def moving_average_naive(xs: list[float], k: int) -> list[float]:
    _check_k(k)
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def moving_average(xs: list[float], k: int) -> list[float]:
    _check_k(k)
    if k > len(xs):
        return []
    s = sum(xs[:k])
    out = [s / k]
    for i in range(k, len(xs)):
        s += xs[i] - xs[i - k]
        out.append(s / k)
    return out


def max_window_sum(xs: list[float], k: int) -> tuple[int, float]:
    _check_k(k)
    if k > len(xs):
        raise ValueError("window larger than data")
    s = best = sum(xs[:k])
    start = 0
    for i in range(k, len(xs)):
        s += xs[i] - xs[i - k]
        if s > best:
            best, start = s, i - k + 1
    return start, best


def sliding_max(xs: list[float], k: int) -> list[float]:
    _check_k(k)
    dq: deque[int] = deque()
    out = []
    for i, x in enumerate(xs):
        while dq and xs[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(xs[dq[0]])
    return out


def longest_streak_above(xs: list[float], threshold: float) -> int:
    best = cur = 0
    for x in xs:
        cur = cur + 1 if x > threshold else 0
        best = max(best, cur)
    return best


def air_quality_co():
    import numpy as np
    import pandas as pd
    repo = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
    df = pd.read_csv(repo / "Projets_M104/Ziyad_Abdennour/AirQuality.csv", sep=";", decimal=",")
    co = df["CO(GT)"].dropna()
    return co.replace(-200, np.nan)


def check() -> None:
    import random
    assert moving_average([1, 2, 3, 4, 5], 2) == [1.5, 2.5, 3.5, 4.5]
    assert sliding_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_window_sum([1, -2, 3, 10, -4, 7, 2, -5], 3) == (3, 13)
    assert longest_streak_above([1, 5, 6, 2, 7, 8, 9, 1], 4) == 3
    assert moving_average([1, 2], 3) == [] and moving_average([4, 5], 1) == [4, 5]
    rng = random.Random(0)
    for _ in range(100):
        xs = [rng.randint(-10, 10) for _ in range(rng.randint(1, 30))]
        k = rng.randint(1, len(xs))
        assert all(abs(a - b) < 1e-9 for a, b in zip(moving_average(xs, k), moving_average_naive(xs, k)))
        assert sliding_max(xs, k) == [max(xs[i:i + k]) for i in range(len(xs) - k + 1)]
    try:
        moving_average([1], 0)
    except ValueError:
        pass
    else:
        raise AssertionError
    co = air_quality_co()
    assert co.isna().sum() == 1683
    clean = co.dropna().tolist()
    ref = co.dropna().rolling(24).mean().dropna().tolist()
    assert all(abs(a - b) < 1e-9 for a, b in zip(moving_average(clean, 24), ref))


if __name__ == "__main__":
    check()
    print("P03: all checks passed")
