"""M01 — Matrix Basics (solution).

Mathematical reasoning
----------------------
A matrix of shape (m, n) is a rectangular table: every row must have n
entries. Addition and scaling are entry-wise; addition requires equal shapes.
The transpose swaps indices (Aᵀ)ij = Aji, so shape (m, n) → (n, m).
A + Aᵀ needs shape(A) = shape(Aᵀ) → A must be square.

Average grades = ½ (T1 + T2) = [[13, 14], [9.5, 11.5], [16.5, 16]].

(A + B)ᵀ = Aᵀ + Bᵀ because both have entry (i, j) equal to Aji + Bji.
Challenge: (A + Aᵀ)ᵀ = Aᵀ + (Aᵀ)ᵀ = Aᵀ + A → symmetric.

Complexity
----------
O(m·n) time and space for every operation.

Edge cases
----------
[] → shape (0, 0); [[]] → (1, 0); ragged → ValueError.
"""

from __future__ import annotations

Matrix = list[list[float]]


def shape(a: Matrix) -> tuple[int, int]:
    if not a:
        return (0, 0)
    n = len(a[0])
    if any(len(r) != n for r in a):
        raise ValueError("ragged matrix: rows have different lengths")
    return (len(a), n)


def mat_add(a: Matrix, b: Matrix) -> Matrix:
    if shape(a) != shape(b):
        raise ValueError(f"shape mismatch {shape(a)} vs {shape(b)}")
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def mat_scale(c: float, a: Matrix) -> Matrix:
    shape(a)
    return [[c * x for x in r] for r in a]


def transpose(a: Matrix) -> Matrix:
    m, n = shape(a)
    return [[a[i][j] for i in range(m)] for j in range(n)]


def is_symmetric(a: Matrix) -> bool:
    m, n = shape(a)
    return m == n and a == transpose(a)


def check() -> None:
    assert shape([[1, 2, 3], [4, 5, 6]]) == (2, 3)
    assert shape([]) == (0, 0) and shape([[]]) == (1, 0)
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    t1 = [[12, 15], [9, 11], [17, 14]]
    t2 = [[14, 13], [10, 12], [16, 18]]
    assert mat_scale(0.5, mat_add(t1, t2)) == [[13, 14], [9.5, 11.5], [16.5, 16]]
    a, b = [[1, 2], [3, 4], [5, 6]], [[0, 1], [1, 0], [2, 2]]
    assert transpose(mat_add(a, b)) == mat_add(transpose(a), transpose(b))
    assert transpose(transpose(a)) == a
    sq = [[1, 7], [2, 3]]
    assert is_symmetric(mat_add(sq, transpose(sq))) and not is_symmetric(sq)
    for bad in (lambda: shape([[1, 2], [3]]), lambda: mat_add([[1]], [[1, 2]])):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError


if __name__ == "__main__":
    check()
    print("M01: all checks passed")
