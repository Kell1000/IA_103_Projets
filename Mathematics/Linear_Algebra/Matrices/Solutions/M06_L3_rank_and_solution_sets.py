"""M06 — Rank and the Nature of a System's Solutions (solution).

Mathematical reasoning
----------------------
Rouché–Capelli. The system is consistent iff b is a combination of the columns
of A, i.e. iff adding b as a column does not add a new independent direction:
rank([A|b]) = rank(A). Adding one column can raise the rank by at most 1;
if it does, the last pivot is in the b column: a row "0 = c ≠ 0".

If consistent, the n - r non-pivot columns (r = rank) are free variables:
solutions = x_p + span(null-space basis), an affine subspace of dimension n - r.

a) rank A = 3 = n → unique: (x, y, z) = (1, 2, 3).
b) row2 - 2·row1 = [0 0 | 1] → none (two parallel lines).
c) rank A = rank [A|b] = 1 < 3 → infinite, 2 free parameters: a PLANE
   x = 1 - y - z.
d) overdetermined but consistent: x = y = 1 satisfies all three → unique
   (rank A = rank [A|b] = 2 = n).

Complexity
----------
O(m · n · min(m, n)) time, O(m·n) space.

Edge cases
----------
tolerance relative to the largest entry; zero system → infinite (if b = 0).
"""

from __future__ import annotations

import numpy as np


def rref(m: list[list[float]], tol: float = 1e-10) -> tuple[np.ndarray, list[int]]:
    r = np.array(m, dtype=float)
    rows, cols = r.shape
    scale = np.abs(r).max() if r.size else 1.0
    scale = scale or 1.0
    pivots: list[int] = []
    row = 0
    for col in range(cols):
        if row == rows:
            break
        p = row + int(np.argmax(np.abs(r[row:, col])))
        if abs(r[p, col]) <= tol * scale:
            continue
        r[[row, p]] = r[[p, row]]
        r[row] /= r[row, col]
        for i in range(rows):
            if i != row:
                r[i] -= r[i, col] * r[row]
        pivots.append(col)
        row += 1
    r[np.abs(r) <= tol * scale] = 0.0
    return r, pivots


def classify(a: list[list[float]], b: list[float]) -> str:
    n = len(a[0])
    aug = [row + [bi] for row, bi in zip(a, b)]
    rank_a = len(rref(a)[1])
    rank_aug = len(rref(aug)[1])
    if rank_aug > rank_a:
        return "none"
    return "unique" if rank_a == n else "infinite"


def general_solution(a: list[list[float]], b: list[float]) -> tuple[np.ndarray, list[np.ndarray]]:
    if classify(a, b) == "none":
        raise ValueError("inconsistent system")
    n = len(a[0])
    r, pivots = rref([row + [bi] for row, bi in zip(a, b)])
    xp = np.zeros(n)
    for i, pc in enumerate(pivots):
        xp[pc] = r[i, n]
    free = [j for j in range(n) if j not in pivots]
    basis = []
    for f in free:
        v = np.zeros(n)
        v[f] = 1.0
        for i, pc in enumerate(pivots):
            v[pc] = -r[i, f]
        basis.append(v)
    return xp, basis


def check() -> None:
    sa = ([[1, 1, 1], [2, -1, 1], [1, 2, -1]], [6, 3, 2])
    sb = ([[1, 2], [2, 4]], [3, 7])
    sc = ([[1, 1, 1], [2, 2, 2]], [1, 2])
    sd = ([[1, 1], [1, -1], [2, 1]], [2, 0, 3])
    assert classify(*sa) == "unique"
    assert np.allclose(general_solution(*sa)[0], [1, 2, 3])
    assert classify(*sb) == "none"
    assert classify(*sc) == "infinite"
    xp, basis = general_solution(*sc)
    assert len(basis) == 2
    a = np.array(sc[0], float)
    for t1, t2 in [(0, 0), (1, -2), (3.5, 0.25)]:
        x = xp + t1 * basis[0] + t2 * basis[1]
        assert np.allclose(a @ x, sc[1])
    assert classify(*sd) == "unique" and np.allclose(general_solution(*sd)[0], [1, 1])
    assert classify([[0, 0], [0, 0]], [0, 0]) == "infinite"
    assert classify([[0, 0]], [1]) == "none"


if __name__ == "__main__":
    check()
    print("M06: all checks passed")
