"""M05 — Matrix Inverse With Gauss–Jordan (solution).

Mathematical reasoning
----------------------
Every row operation is a left-multiplication by an elementary matrix E_k.
If E_p…E_1 A = I then E_p…E_1 = A⁻¹, and applying the same product to I gives
E_p…E_1 I = A⁻¹. Hence [A | I] → [I | A⁻¹].

2×2: A = [[4,7],[2,6]], det = 10, A⁻¹ = 1/10 [[6,-7],[-2,4]] = [[0.6,-0.7],[-0.2,0.4]].

Toy cipher: K = [[3,3],[2,5]], det = 9 ≠ 0, K⁻¹ = 1/9 [[5,-3],[-2,3]].
[42, 31] → [(5·42 - 3·31)/9, (-2·42 + 3·31)/9] = [117/9, 9/9] = [13, 1] = "MA"
[84, 80] → [(420 - 240)/9, (-168 + 240)/9] = [20, 8]            = "TH"
Message: "MATH".

det K = 0 (K = [[2,4],[1,2]]): K is not injective, e.g. K@[2,0] = K@[0,1] =
[4,2]: two messages give the same code, decoding is impossible.

Hilbert H10 has condition number ≈ 1.6e13: errors are amplified ~1e13 times.
solve() (elimination) is typically more accurate than forming H⁻¹ then
multiplying, and it is ~3x cheaper. Rule: never invert to solve a system.

Challenge: (AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = AA⁻¹ = I. To undo "B then A" you
undo A first, then B (like taking off shoes then socks).

Complexity
----------
O(n³) time, O(n²) space.

Edge cases
----------
singular → ValueError; zero first pivot → swap; identity → identity.
"""

from __future__ import annotations

import numpy as np

Matrix = list[list[float]]


def inverse(a: Matrix, tol: float = 1e-12) -> Matrix:
    n = len(a)
    m = [list(map(float, row)) + [1.0 if i == j else 0.0 for j in range(n)]
         for i, row in enumerate(a)]
    scale = max((abs(x) for row in a for x in row), default=1.0) or 1.0
    for col in range(n):
        p = max(range(col, n), key=lambda i: abs(m[i][col]))
        if abs(m[p][col]) <= tol * scale:
            raise ValueError("matrix is singular")
        m[col], m[p] = m[p], m[col]
        piv = m[col][col]
        m[col] = [x / piv for x in m[col]]
        for i in range(n):
            if i != col and m[i][col] != 0:
                f = m[i][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[col])]
    return [row[n:] for row in m]


KEY = [[3, 3], [2, 5]]


def encode(word: str, key: Matrix = KEY) -> list[list[int]]:
    nums = [ord(ch) - 64 for ch in word.upper()]
    k = np.array(key)
    return [(k @ np.array(nums[i:i + 2])).tolist() for i in range(0, len(nums), 2)]


def decode(blocks: list[list[float]], key: Matrix = KEY) -> str:
    kinv = np.array(inverse(key))
    letters = []
    for blk in blocks:
        letters += [chr(int(round(x)) + 64) for x in kinv @ np.array(blk, float)]
    return "".join(letters)


def hilbert(n: int) -> np.ndarray:
    return np.array([[1 / (i + j + 1) for j in range(n)] for i in range(n)])


def check() -> None:
    assert np.allclose(inverse([[2, 0], [0, 4]]), [[0.5, 0.0], [0.0, 0.25]])
    a = [[4, 7], [2, 6]]
    assert np.allclose(np.array(a) @ np.array(inverse(a)), np.eye(2))
    assert np.allclose(inverse(a), [[0.6, -0.7], [-0.2, 0.4]])
    assert np.allclose(inverse([[0, 1], [1, 0]]), [[0, 1], [1, 0]])
    assert decode([[42, 31], [84, 80]]) == "MATH"
    assert decode(encode("MATRIX")) == "MATRIX"
    bad = np.array([[2, 4], [1, 2]])
    assert (bad @ [2, 0]).tolist() == (bad @ [0, 1]).tolist()
    try:
        inverse(bad.tolist())
    except ValueError:
        pass
    else:
        raise AssertionError
    rng = np.random.default_rng(5)
    x, y = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    assert np.allclose(inverse((x @ y).tolist()),
                       np.array(inverse(y.tolist())) @ np.array(inverse(x.tolist())))


def hilbert_errors(n: int = 10) -> tuple[float, float]:
    h = hilbert(n)
    ones = np.ones(n)
    b = h @ ones
    err_inv = np.abs(np.array(inverse(h.tolist(), tol=0)) @ b - ones).max()
    err_solve = np.abs(np.linalg.solve(h, b) - ones).max()
    return float(err_inv), float(err_solve)


if __name__ == "__main__":
    check()
    print("Hilbert(10) max error: inverse@b = %.2e, solve = %.2e" % hilbert_errors())
    print("M05: all checks passed")
