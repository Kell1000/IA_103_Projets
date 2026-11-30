"""M02 — Matrix Multiplication From Scratch (solution).

Mathematical reasoning
----------------------
(AB)ij = Σ_k A_ik B_kj: k runs over the shared dimension n, so A must have as
many columns as B has rows. Total: m·n·p multiplications → O(n³) when square
(doubling n multiplies the time by ≈ 2³ = 8).

Bakery: (Q P)[d][0] = revenue of day d, (Q P)[d][1] = cost of day d.
Q P = [[111.0, 48.2], [152.0, 66.5]]. Profit = (Q P) · [1, -1]ᵀ
= [62.8, 85.5].

Non-commutativity: A = [[0,1],[0,0]], B = [[0,0],[1,0]] → AB = [[1,0],[0,0]],
BA = [[0,0],[0,1]]. Commuting example: any A with A² (or with I).

NumPy: A * B multiplies entry by entry (Hadamard product, same shape needed),
A @ B is the matrix product.

Complexity
----------
Time O(m·n·p); space O(m·p) for the result.

Edge cases
----------
row (1×n) @ column (n×1) → 1×1 = dot product; column @ row → n×n outer product.
"""

from __future__ import annotations

Matrix = list[list[float]]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    m, n = len(a), len(a[0]) if a else 0
    if len(b) != n:
        raise ValueError(f"inner dimensions differ: ({m},{n}) @ ({len(b)},…)")
    p = len(b[0]) if b else 0
    c = [[0.0] * p for _ in range(m)]
    for i in range(m):
        for j in range(p):
            s = 0.0
            for k in range(n):
                s += a[i][k] * b[k][j]
            c[i][j] = s
    return c


def check() -> None:
    assert matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    q = [[30, 12, 5], [25, 20, 8]]
    p = [[1.2, 0.5], [2.5, 1.1], [9.0, 4.0]]
    qp = matmul(q, p)
    assert all(abs(x - y) < 1e-9 for r, s in zip(qp, [[111.0, 48.2], [152.0, 66.5]])
               for x, y in zip(r, s))
    profit = matmul(qp, [[1], [-1]])
    assert abs(profit[0][0] - 62.8) < 1e-9 and abs(profit[1][0] - 85.5) < 1e-9
    a, b = [[0, 1], [0, 0]], [[0, 0], [1, 0]]
    assert matmul(a, b) != matmul(b, a)
    assert matmul([[1, 2, 3]], [[4], [5], [6]]) == [[32]]
    assert matmul([[1], [2]], [[3, 4]]) == [[3, 4], [6, 8]]
    try:
        matmul([[1, 2]], [[1, 2]])
    except ValueError:
        pass
    else:
        raise AssertionError
    import numpy as np
    rng = np.random.default_rng(0)
    x, y = rng.normal(size=(4, 3)), rng.normal(size=(3, 5))
    assert np.allclose(matmul(x.tolist(), y.tolist()), x @ y)


if __name__ == "__main__":
    check()
    print("M02: all checks passed")
