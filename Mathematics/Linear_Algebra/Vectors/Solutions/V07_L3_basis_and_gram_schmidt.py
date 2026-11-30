"""V07 — Basis, Coordinates and Gram–Schmidt (solution).

Mathematical reasoning
----------------------
1. B has 3 vectors in R³; row reduction gives rank 3 → independent → basis.
2. c1 b1 + c2 b2 + c3 b3 = v is the linear system P c = v where the columns of
   P are b1, b2, b3. Here: c1 + c2 = 2, c1 + c3 = 3, c2 + c3 = 5
   → summing: c1 + c2 + c3 = 5 → c3 = 3, c2 = 2, c1 = 0. So v = 0·b1 + 2·b2 + 3·b3.
3. Gram–Schmidt: w_k = v_k - Σ_{j<k} (v_k·e_j) e_j, e_k = w_k / ||w_k||.
   Each w_k is orthogonal to all previous e_j (projection removed, V05).
4. For an orthonormal basis, v·e_i = Σ_j c_j (e_j·e_i) = c_i: coordinates are
   just dot products. With B, b_i·b_j ≠ 0 for i≠j, so cross-terms remain.
5. (2,4,6) = 2·(1,2,3) leaves a zero remainder → dropped. Output: 2 vectors,
   the span is a plane (dimension 2).

Challenge: classical GS projects the ORIGINAL v_k on each e_j; rounding errors
accumulate and orthogonality is lost (≈ 0.5 for the ε=1e-8 example). The
modified version subtracts projections from the UPDATED vector one by one and
keeps orthogonality ≈ 1e-8.

Complexity
----------
O(k² n) time, O(k n) space.

Edge cases
----------
zero / dependent vectors are skipped (relative tolerance); nearly parallel
vectors -> use modified GS.
"""

from __future__ import annotations

import math

import numpy as np

B = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]


def coordinates(v: list[float], basis: list[list[float]]) -> list[float]:
    p = np.array(basis, dtype=float).T          # basis vectors as columns
    return np.linalg.solve(p, np.array(v, dtype=float)).tolist()


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def gram_schmidt(vectors: list[list[float]], tol: float = 1e-10,
                 modified: bool = True) -> list[list[float]]:
    basis: list[list[float]] = []
    for v in vectors:
        w = [float(x) for x in v]
        ref = math.sqrt(_dot(w, w))
        for e in basis:
            c = _dot(w if modified else v, e)
            w = [a - c * b for a, b in zip(w, e)]
        n = math.sqrt(_dot(w, w))
        if n > tol * max(ref, 1.0):
            basis.append([a / n for a in w])
    return basis


def max_off_diagonal(basis: list[list[float]]) -> float:
    return max((abs(_dot(a, b)) for i, a in enumerate(basis) for b in basis[i + 1:]),
               default=0.0)


def check() -> None:
    from V06_L3_linear_independence import is_independent  # same folder
    assert is_independent(B)
    c = coordinates([2, 3, 5], B)
    assert np.allclose(c, [0, 2, 3])
    assert np.allclose(coordinates([1, 1, 0], B), [1, 0, 0])
    e = gram_schmidt(B)
    assert len(e) == 3
    assert np.allclose(np.array(e) @ np.array(e).T, np.eye(3))
    v = [2, 3, 5]
    coords_e = [_dot(v, ei) for ei in e]
    assert np.allclose(sum(ci * np.array(ei) for ci, ei in zip(coords_e, e)), v)
    assert len(gram_schmidt([[1, 2, 3], [2, 4, 6], [0, 1, 0]])) == 2
    assert gram_schmidt([[0, 0, 0]]) == []
    eps = 1e-8
    hard = [[1, eps, 0, 0], [1, 0, eps, 0], [1, 0, 0, eps]]
    assert max_off_diagonal(gram_schmidt(hard, modified=False)) > 0.1
    assert max_off_diagonal(gram_schmidt(hard, modified=True)) < 1e-6


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    check()
    print("V07: all checks passed")
