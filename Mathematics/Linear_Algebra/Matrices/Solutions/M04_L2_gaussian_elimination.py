"""M04 — Solving Linear Systems With Gaussian Elimination (solution).

Mathematical reasoning
----------------------
Row operations are reversible (swap back, divide back, subtract back), so a
vector satisfies the old system iff it satisfies the new one: the solution
set is unchanged. Elimination produces an upper-triangular system solved
bottom-up.

Café: unknowns (c, k, j) = prices of coffee, croissant, juice.
    2c + k + j = 10 ;  c + 2k = 6.5 ;  c + k + 2j = 10.5
Solution c = 2.5, k = 2.0, j = 3.0.

Pivoting: without it the multiplier is 1/1e-17 = 1e17 and the second row
becomes y·(1 - 1e17) = 2 - 1e17. In double precision 1 - 1e17 == -1e17 and
2 - 1e17 == -1e17, so y = 1 (fine) but then x = (1 - y)/1e-17 = 0: completely
wrong. With pivoting we eliminate using the row whose pivot is 1, the
multiplier is 1e-17 and nothing is lost: x ≈ 1, y ≈ 1.

Challenge: elimination costs O(n³) and depends only on A; each extra right-hand
side costs O(n²). Applying operations to [A | B] at once (or storing them as
L in A = LU) avoids redoing the O(n³) part k times.

Complexity
----------
Forward elimination ≈ 2n³/3 flops → O(n³); back-substitution O(n²).
Space O(n²) for the working copy.

Edge cases
----------
zero leading pivot → swapped; singular (pivot ≈ 0 relative to scale) →
ValueError; 1×1 → x = b/a.
"""

from __future__ import annotations

Matrix = list[list[float]]


def solve(a: Matrix, b: list[float] | Matrix, pivoting: bool = True,
          tol: float = 1e-12) -> list[float] | Matrix:
    """Solve A x = b. `b` may be a vector or a list of rows (matrix B, challenge)."""
    n = len(a)
    multi = bool(b) and isinstance(b[0], list)
    rhs = [list(map(float, r)) for r in b] if multi else [[float(x)] for x in b]
    m = [list(map(float, row)) + rhs[i] for i, row in enumerate(a)]
    k = len(rhs[0])
    scale = max((abs(x) for row in a for x in row), default=1.0) or 1.0
    for col in range(n):
        if pivoting:
            p = max(range(col, n), key=lambda i: abs(m[i][col]))
        else:
            p = next((i for i in range(col, n) if m[i][col] != 0), col)
        # the naive variant only stops on an exact zero (that is its weakness)
        if m[p][col] == 0 or (pivoting and abs(m[p][col]) <= tol * scale):
            raise ValueError("matrix is singular (or nearly)")
        m[col], m[p] = m[p], m[col]
        for i in range(col + 1, n):
            f = m[i][col] / m[col][col]
            for j in range(col, n + k):
                m[i][j] -= f * m[col][j]
    x = [[0.0] * k for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for c in range(k):
            s = m[i][n + c] - sum(m[i][j] * x[j][c] for j in range(i + 1, n))
            x[i][c] = s / m[i][i]
    return x if multi else [r[0] for r in x]


def check() -> None:
    import numpy as np
    x = solve([[2, 1], [1, 3]], [3, 5])
    assert np.allclose(x, [0.8, 1.4])
    a = [[2, 1, 1], [1, 2, 0], [1, 1, 2]]
    b = [10.0, 6.5, 10.5]
    prices = solve(a, b)
    assert np.allclose(prices, [2.5, 2.0, 3.0])
    assert np.allclose(np.array(a) @ prices, b)
    hard_a, hard_b = [[1e-17, 1], [1, 1]], [1, 2]
    no_piv = solve(hard_a, hard_b, pivoting=False)
    piv = solve(hard_a, hard_b)
    assert abs(no_piv[0] - 1) > 0.5          # catastrophic error
    assert np.allclose(piv, [1, 1])
    assert np.allclose(solve([[0, 1], [1, 0]], [2, 3]), [3, 2])
    assert solve([[4]], [2]) == [0.5]
    bm = [[1, 0], [0, 1], [2, 2]]
    assert np.allclose(solve(a, bm), np.linalg.solve(np.array(a, float), np.array(bm, float)))
    try:
        solve([[1, 2], [2, 4]], [1, 2])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("M04: all checks passed")
