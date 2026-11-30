"""V02 — Dot Product and Norms (solution).

Mathematical reasoning
----------------------
dot(u, v) = sum(u_i * v_i). The L2 norm is sqrt(u·u): the dot product of a
vector with itself is the sum of its squared components (Pythagoras in n-D).

Robot d = (3, -4):
* blocks driven on a grid    -> L1  = |3| + |-4| = 7
* straight-line distance     -> L2  = sqrt(9 + 16) = 5
* king moves (both axes)     -> Linf = max(3, 4) = 4

Ordering ||u||inf <= ||u||2 <= ||u||1: the largest component is always part
of the sum of squares (first inequality); and (sum |u_i|)^2 contains all the
squares plus non-negative cross-terms (second inequality).

Cauchy–Schwarz |u·v| <= ||u|| ||v|| follows from u·v = ||u|| ||v|| cos(theta)
with |cos(theta)| <= 1.

Complexity
----------
All functions: O(n) time, O(1) extra space.

Edge cases
----------
zero vector -> every norm is 0; norm_inf([]) is defined here as 0 (norm of
the zero vector of R^0); dot with different lengths -> ValueError.
"""

from __future__ import annotations

import math
import random


def dot(u: list[float], v: list[float]) -> float:
    if len(u) != len(v):
        raise ValueError("dimension mismatch")
    return sum(a * b for a, b in zip(u, v))


def norm_l1(u: list[float]) -> float:
    return sum(abs(a) for a in u)


def norm_l2(u: list[float]) -> float:
    return math.sqrt(dot(u, u))


def norm_inf(u: list[float]) -> float:
    return max((abs(a) for a in u), default=0)


def norm_p(u: list[float], p: float) -> float:
    """Challenge: general p-norm (p >= 1)."""
    m = norm_inf(u)
    if m == 0:
        return 0.0
    # factor out the max to avoid overflow for large p
    return m * sum((abs(a) / m) ** p for a in u) ** (1 / p)


def check() -> None:
    assert dot([1, 2, 3], [4, -5, 6]) == 12
    assert (norm_l1([3, -4]), norm_l2([3, -4]), norm_inf([3, -4])) == (7, 5.0, 4)
    assert norm_l2([0, 0, 0]) == 0 and norm_inf([]) == 0
    rng = random.Random(0)
    for _ in range(3):
        u = [rng.uniform(-5, 5) for _ in range(4)]
        v = [rng.uniform(-5, 5) for _ in range(4)]
        assert abs(dot(u, v)) <= norm_l2(u) * norm_l2(v) + 1e-12
        assert norm_inf(u) <= norm_l2(u) <= norm_l1(u)
    assert abs(norm_p([3, -4], 2) - 5) < 1e-12
    assert abs(norm_p([3, -4, 1], 200) - 4) < 0.05
    try:
        dot([1], [1, 2])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("V02: all checks passed")
