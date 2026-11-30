"""M03 — The Determinant: Two Algorithms and a Meaning (solution).

Mathematical reasoning
----------------------
Cofactor expansion: det A = Σ_j (-1)^j a_0j det(M_0j). Its cost satisfies
T(n) = n·T(n-1) + n → O(n!) multiplications: ≈ 2.4e18 for n = 20, impossible.

Elimination: row-replacement (R_i ← R_i - f R_p) keeps det, a swap negates it.
At the end the matrix is triangular and det = (-1)^swaps · Π diag.
Cost ≈ n³/3 multiplications → O(n³): ≈ 2 700 for n = 20.

Geometry: |det A| is the area of the image of the unit square.
[[2,1],[0,3]] → 6. [[1,2],[2,4]] → 0: the columns are parallel, the square
is flattened onto a line (A is singular, information is lost).

det(2A) = 2³ det A = 40 for 3×3 (each of the 3 rows is scaled by 2).
det(Aᵀ) = det A = 5.

Challenge: cross = det([[Bx-Ax, Cx-Ax], [By-Ay, Cy-Ay]]) > 0 ⇔ C is on the
left of A→B (counter-clockwise), < 0 right, = 0 collinear.

Complexity
----------
cofactor: O(n!) time, O(n²) recursion memory. elimination: O(n³) time, O(n²).

Edge cases
----------
[] → 1 (empty product, by convention); zero pivot → swap with a lower row;
non-square → ValueError.
"""

from __future__ import annotations

Matrix = list[list[float]]


def _check_square(a: Matrix) -> int:
    n = len(a)
    if any(len(r) != n for r in a):
        raise ValueError("determinant requires a square matrix")
    return n


def det_cofactor(a: Matrix, counter: list[int] | None = None) -> float:
    n = _check_square(a)
    if n == 0:
        return 1
    if n == 1:
        return a[0][0]
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in a[1:]]
        if counter is not None:
            counter[0] += 1
        total += (-1) ** j * a[0][j] * det_cofactor(minor, counter)
    return total


def det_elimination(a: Matrix, counter: list[int] | None = None) -> float:
    n = _check_square(a)
    m = [list(map(float, r)) for r in a]
    sign = 1.0
    for col in range(n):
        p = max(range(col, n), key=lambda i: abs(m[i][col]))
        if m[p][col] == 0:
            return 0.0
        if p != col:
            m[col], m[p] = m[p], m[col]
            sign = -sign
        for i in range(col + 1, n):
            f = m[i][col] / m[col][col]
            for j in range(col, n):
                m[i][j] -= f * m[col][j]
                if counter is not None:
                    counter[0] += 1
    prod = sign
    for i in range(n):
        prod *= m[i][i]
    return prod


def orientation(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> str:
    d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return "left" if d > 0 else "right" if d < 0 else "collinear"


def multiplication_counts(n: int) -> tuple[int, int]:
    import random
    rng = random.Random(n)
    a = [[rng.random() for _ in range(n)] for _ in range(n)]
    c1, c2 = [0], [0]
    det_cofactor(a, c1)
    det_elimination(a, c2)
    return c1[0], c2[0]


def check() -> None:
    import numpy as np
    assert det_cofactor([[1, 2], [3, 4]]) == -2
    assert det_elimination([[0, 1], [1, 0]]) == -1.0
    assert det_cofactor([]) == 1 and det_cofactor([[7]]) == 7
    assert abs(det_elimination([[2, 1], [0, 3]]) - 6) < 1e-12
    assert det_elimination([[1, 2], [2, 4]]) == 0
    rng = np.random.default_rng(3)
    for n in (3, 4, 5):
        a = rng.normal(size=(n, n))
        ref = np.linalg.det(a)
        assert abs(det_cofactor(a.tolist()) - ref) < 1e-9
        assert abs(det_elimination(a.tolist()) - ref) < 1e-9
        assert abs(det_elimination((2 * a).tolist()) - 2 ** n * ref) < 1e-8
    cof, eli = multiplication_counts(6)
    assert cof > 10 * eli
    assert orientation((0, 0), (1, 0), (0, 1)) == "left"
    assert orientation((0, 0), (1, 0), (2, 0)) == "collinear"
    try:
        det_elimination([[1, 2, 3], [4, 5, 6]])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    for n in (3, 6, 9):
        print(f"n={n}: cofactor steps, elimination steps =", multiplication_counts(n))
    print("M03: all checks passed")
