"""V06 — Testing Linear Independence (solution).

Mathematical reasoning
----------------------
Elementary row operations (swap, scale by c≠0, add a multiple of another row)
do not change the span of the rows, so they preserve the rank. After
elimination the non-zero rows are independent (staircase shape), so
rank = number of pivots. k vectors are independent ⇔ rank = k.

The rank is at most min(k, n): there cannot be more pivots than columns.
Hence k > n vectors are always dependent — family c) (3 vectors in R²) is
dependent with no computation.

a) v2 - v1 = (3,3,3) = v3 - v2  ⇒  v1 - 2 v2 + v3 = 0  → (c1,c2,c3) = (1,-2,1).
b) triangular, non-zero diagonal → rank 3, independent.
d) (2,4,6,8) = 2·(1,2,3,4) → rank 1.

VAT example: VAT = 0.2·HT and TTC = 1.2·HT, so the three columns span a
1-dimensional space: rank(X) = 1 < 3, XᵀX is singular and the regression
coefficients are not unique (perfect multicollinearity).

Complexity
----------
O(k · n · min(k, n)) time; O(k·n) space for the working copy.

Edge cases
----------
empty family -> rank 0, independent (vacuously); a zero vector -> always
dependent; noise below `tol` is treated as zero (tolerance relative to the
largest entry).
"""

from __future__ import annotations


def row_reduce(vectors: list[list[float]], tol: float = 1e-10) -> list[list[float]]:
    """Return the non-zero rows of an echelon form (partial pivoting)."""
    rows = [list(map(float, v)) for v in vectors]
    if not rows:
        return []
    n = len(rows[0])
    scale = max((abs(x) for r in rows for x in r), default=0.0) or 1.0
    pivot_row = 0
    for col in range(n):
        if pivot_row == len(rows):
            break
        best = max(range(pivot_row, len(rows)), key=lambda i: abs(rows[i][col]))
        if abs(rows[best][col]) <= tol * scale:
            continue
        rows[pivot_row], rows[best] = rows[best], rows[pivot_row]
        p = rows[pivot_row]
        for i in range(pivot_row + 1, len(rows)):
            f = rows[i][col] / p[col]
            rows[i] = [a - f * b for a, b in zip(rows[i], p)]
        pivot_row += 1
    return rows[:pivot_row]


def rank(vectors: list[list[float]], tol: float = 1e-10) -> int:
    return len(row_reduce(vectors, tol))


def is_independent(vectors: list[list[float]]) -> bool:
    return rank(vectors) == len(vectors)


def check() -> None:
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert rank(a) == 2 and not is_independent(a)
    assert is_independent([[1, 0, 0], [1, 1, 0], [1, 1, 1]])
    assert not is_independent([[1, 2], [3, 4], [5, 6]])
    assert rank([[2, 4, 6, 8], [1, 2, 3, 4]]) == 1
    assert [x - 2 * y + z for x, y, z in zip(*a)] == [0, 0, 0]
    assert rank([[1, 2], [2, 4]]) == 1 and is_independent([[1, 0], [0, 1]])
    assert rank([]) == 0 and is_independent([])
    assert not is_independent([[0, 0, 0], [1, 2, 3]])
    assert rank([[1, 1], [1, 1 + 1e-13]]) == 1
    ht = [10.0, 25.0, 40.0]
    vat = [0.2 * x for x in ht]
    ttc = [x + y for x, y in zip(ht, vat)]
    assert rank([ht, vat, ttc]) == 1
    try:
        import numpy as np
        rng = np.random.default_rng(1)
        m = rng.normal(size=(5, 4)) @ rng.normal(size=(4, 6))  # rank 4
        assert rank(m.tolist()) == np.linalg.matrix_rank(m) == 4
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    print("V06: all checks passed")
