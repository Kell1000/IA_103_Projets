"""V05 — Vector Projection and Orthogonal Decomposition (solution).

Mathematical reasoning
----------------------
We look for c such that the remainder b - c·a is orthogonal to a:
    (b - c·a)·a = 0  ⇔  b·a - c (a·a) = 0  ⇔  c = (a·b)/(a·a).
So proj_a(b) = (a·b / a·a) a, and b = proj + (b - proj) with the second part ⟂ a.

Closest point (challenge): f(c) = ||b - c a||² = b·b - 2c a·b + c² a·a.
f'(c) = -2 a·b + 2c a·a = 0  ⇒ same c. f'' = 2 a·a > 0 → minimum.

Trolley: F = (30, 40), d = (1, 0). Useful part (30, 0), wasted (0, 40).
Useful fraction of the force magnitude: 30/50 = 60 %.

Data: projecting y = (2,3,4) on 1 = (1,1,1) gives c = (2+3+4)/3 = 3: every
coordinate equals the MEAN of y. The orthogonal part y - ȳ1 = (-1, 0, 1) is
the vector of deviations; its squared length 2 is the sum of squares, so
||orthogonal||²/n is the (population) variance. Regression = projection.

Complexity
----------
O(n) time, O(n) space.

Edge cases
----------
a = 0 -> ValueError (no line to project on); b ∥ a -> orthogonal part 0;
b ⟂ a -> projection 0.
"""

from __future__ import annotations


def _dot(u: list[float], v: list[float]) -> float:
    return sum(x * y for x, y in zip(u, v, strict=True))


def project(b: list[float], a: list[float]) -> list[float]:
    aa = _dot(a, a)
    if aa == 0:
        raise ValueError("cannot project onto the zero vector")
    c = _dot(a, b) / aa
    return [c * x for x in a]


def decompose(b: list[float], a: list[float]) -> tuple[list[float], list[float]]:
    p = project(b, a)
    return p, [x - y for x, y in zip(b, p)]


def check() -> None:
    assert project([2, 3], [1, 0]) == [2.0, 0.0]
    par, orth = decompose([30, 40], [1, 0])
    assert par == [30.0, 0.0] and orth == [0.0, 40.0]
    par, orth = decompose([2, 3, 4], [1, 1, 1])
    assert par == [3.0, 3.0, 3.0] and orth == [-1.0, 0.0, 1.0]
    b, a = [1.7, -2.2, 0.4], [0.3, 5.0, -1.0]
    par, orth = decompose(b, a)
    assert abs(_dot(orth, a)) < 1e-12
    assert all(abs(p + o - x) < 1e-12 for p, o, x in zip(par, orth, b))
    assert decompose([2, 4], [1, 2])[1] == [0.0, 0.0]
    assert project([0, 1], [1, 0]) == [0.0, 0.0]
    try:
        project([1, 2], [0, 0])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("V05: all checks passed")
