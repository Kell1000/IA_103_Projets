"""V04 — Unit Vectors and Angles (solution).

Mathematical reasoning
----------------------
|| u / ||u|| || = ||u|| / ||u|| = 1 because the norm is homogeneous:
||c·u|| = |c|·||u||. The zero vector has norm 0, division is impossible: it has
no direction.

cos(theta) = u·v / (||u|| ||v||). In exact arithmetic this lies in [-1, 1]
(Cauchy–Schwarz), but in floating point it can come out as 1.0000000000000002
(e.g. u = v = (1.1, 2.2, 3.3)), and math.acos raises "math domain error". Fix: clamp to [-1, 1].

Drone: velocity (3,4,0), wind (-1,0,0). cos = -3/5 → angle ≈ 126.87°.
The wind component along the motion is (v̂·w) = -0.6 (opposing), the
perpendicular part is 0.8. It is "more crosswind than headwind" — the
threshold is 135°: beyond it the opposing component exceeds the side one
(|cos| > |sin| ⇔ angle > 135°).

Pairs: [2,3]·[-3,2] = 0 → orthogonal; [2,4] = 2·[1,2] → parallel (0°);
[1,0] vs [-1,0.1] → ≈ 174.3°, nearly opposite.

Challenge: atan2(||u×v||, u·v) never calls acos near ±1, where acos loses
precision (its derivative is infinite there); for a 1e-9 rad angle, the
acos version returns 0 while atan2 returns ≈ 5.7e-8 degrees.

Complexity
----------
O(n) time, O(n) space for normalize (new list), O(1) extra for angle_deg.

Edge cases
----------
zero vector -> ValueError; identical vectors -> 0.0; opposite -> 180.0.
"""

from __future__ import annotations

import math


def _norm(u: list[float]) -> float:
    return math.sqrt(sum(a * a for a in u))


def normalize(u: list[float]) -> list[float]:
    n = _norm(u)
    if n == 0:
        raise ValueError("cannot normalize the zero vector")
    return [a / n for a in u]


def angle_deg(u: list[float], v: list[float]) -> float:
    nu, nv = _norm(u), _norm(v)
    if nu == 0 or nv == 0:
        raise ValueError("angle undefined with the zero vector")
    cos = sum(a * b for a, b in zip(u, v, strict=True)) / (nu * nv)
    cos = max(-1.0, min(1.0, cos))  # clamp rounding errors
    return math.degrees(math.acos(cos))


def classify(u: list[float], v: list[float], tol_deg: float = 1.0) -> str:
    a = angle_deg(u, v)
    if abs(a - 90) <= tol_deg:
        return "orthogonal"
    if a <= tol_deg:
        return "parallel"
    if a >= 180 - 10:
        return "nearly opposite"
    return "other"


def angle_deg_atan2(u: list[float], v: list[float]) -> float:
    """Challenge: 3-D robust angle via cross product."""
    cx = u[1] * v[2] - u[2] * v[1]
    cy = u[2] * v[0] - u[0] * v[2]
    cz = u[0] * v[1] - u[1] * v[0]
    return math.degrees(math.atan2(math.sqrt(cx * cx + cy * cy + cz * cz),
                                   sum(a * b for a, b in zip(u, v))))


def check() -> None:
    assert normalize([3, 4]) == [0.6, 0.8]
    assert abs(_norm(normalize([1, 2, 3])) - 1) < 1e-12
    assert angle_deg([1, 0], [0, 1]) == 90.0
    assert angle_deg([1, 1e-8], [1, 1e-8]) == 0.0
    assert angle_deg([1.1, 2.2, 3.3], [1.1, 2.2, 3.3]) == 0.0  # naive acos crashes
    assert angle_deg([1, 0], [-2, 0]) == 180.0
    assert abs(angle_deg([3, 4, 0], [-1, 0, 0]) - 126.8698976) < 1e-6
    assert classify([2, 3], [-3, 2]) == "orthogonal"
    assert classify([1, 2], [2, 4]) == "parallel"
    assert classify([1, 0], [-1, 0.1]) == "nearly opposite"
    tiny = angle_deg_atan2([1, 0, 0], [1, 1e-9, 0])
    assert abs(tiny - math.degrees(1e-9)) < 1e-15
    for bad in ([0, 0], [0.0]):
        try:
            normalize(bad)
        except ValueError:
            pass
        else:
            raise AssertionError


if __name__ == "__main__":
    check()
    print("V04: all checks passed")
