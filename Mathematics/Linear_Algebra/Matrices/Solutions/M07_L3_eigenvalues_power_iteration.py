"""M07 — Eigenvalues, Eigenvectors and Power Iteration (solution).

Mathematical reasoning
----------------------
det(A - λI) = λ² - tr(A) λ + det(A) for 2×2 matrices.
A = [[2,1],[1,2]]: tr 4, det 3 → λ = 3, 1. Eigenvectors (1,1) (stretched ×3)
and (1,-1) (unchanged): the matrix stretches along the diagonal.

Power iteration: v0 = c1 v1 + c2 v2 ⇒ A^k v0 = c1 λ1^k v1 + c2 λ2^k v2
= λ1^k (c1 v1 + c2 (λ2/λ1)^k v2). If |λ1| > |λ2| and c1 ≠ 0, the direction
converges to v1, with error ∝ |λ2/λ1|^k (here (1/3)^k).

Rotation by 90°: λ² + 1 = 0 → λ = ±i. No real direction is preserved, both
eigenvalues have |λ| = 1: the vector just keeps rotating, no convergence.

Markov chain: T = [[0.9, 0.2], [0.1, 0.8]] (column j = where clients of j go).
Eigenvalue 1: (T - I) s = 0 ⇒ -0.1 s_A + 0.2 s_B = 0 ⇒ s_A = 2 s_B
⇒ shares (2/3, 1/3) whatever the starting shares (second eigenvalue 0.7 < 1
makes the initial difference vanish as 0.7^k).

Complexity
----------
Each iteration O(n²) (matrix–vector product); iterations ≈ log(tol)/log|λ2/λ1|.

Edge cases
----------
complex eigenvalues → no convergence (we report it); ±λ → oscillation;
v0 ⟂ v1 → in theory stuck, in practice rounding rescues it (use a random v0);
zero matrix → Av = 0, ValueError.
"""

from __future__ import annotations

import cmath

import numpy as np


def eig_2x2(a: list[list[float]]) -> tuple[complex | float, complex | float]:
    (p, q), (r, s) = a
    tr, det = p + s, p * s - q * r
    disc = tr * tr - 4 * det
    root = cmath.sqrt(disc) if disc < 0 else disc ** 0.5
    l1, l2 = (tr + root) / 2, (tr - root) / 2
    return l1, l2


def power_iteration(a, iters: int = 1000, tol: float = 1e-12,
                    seed: int = 0) -> tuple[float, np.ndarray, bool]:
    """Return (eigenvalue, unit eigenvector, converged)."""
    a = np.asarray(a, dtype=float)
    v = np.random.default_rng(seed).normal(size=a.shape[0])
    v /= np.linalg.norm(v)
    lam = 0.0
    for _ in range(iters):
        w = a @ v
        nw = np.linalg.norm(w)
        if nw == 0:
            raise ValueError("A v = 0: eigenvalue 0 / zero matrix")
        w /= nw
        lam_new = float(w @ a @ w)          # Rayleigh quotient
        if np.linalg.norm(w - np.sign(w @ v) * v) < tol:
            return lam_new, w, True
        v, lam = w, lam_new
    return lam, v, False


def stationary_distribution(t) -> np.ndarray:
    _, v, ok = power_iteration(t)
    if not ok:
        raise RuntimeError("no convergence")
    return v / v.sum()


def pagerank(links: dict[int, list[int]], n: int, d: float = 0.85) -> np.ndarray:
    m = np.zeros((n, n))
    for src, dests in links.items():
        for dst in dests:
            m[dst, src] = 1 / len(dests)
    g = d * m + (1 - d) / n * np.ones((n, n))
    return stationary_distribution(g)


def check() -> None:
    a = [[2, 1], [1, 2]]
    assert eig_2x2(a) == (3.0, 1.0)
    lam, v, ok = power_iteration(a)
    assert ok and abs(lam - 3) < 1e-9
    assert np.allclose(np.array(a) @ v, lam * v)
    assert np.allclose(np.abs(v), [2 ** -0.5, 2 ** -0.5])
    l1, l2 = eig_2x2([[0, -1], [1, 0]])
    assert l1 == 1j and l2 == -1j
    assert power_iteration([[0, -1], [1, 0]], iters=200)[2] is False
    t = [[0.9, 0.2], [0.1, 0.8]]
    s = stationary_distribution(t)
    assert np.allclose(s, [2 / 3, 1 / 3])
    for start in ([1, 0], [0.3, 0.7]):
        x = np.array(start, float)
        for _ in range(200):
            x = np.array(t) @ x
        assert np.allclose(x, [2 / 3, 1 / 3])
    pr = pagerank({0: [1, 2], 1: [2], 2: [0], 3: [2]}, 4)
    assert abs(pr.sum() - 1) < 1e-12 and int(np.argmax(pr)) == 2
    rng = np.random.default_rng(2)
    m = rng.normal(size=(5, 5))
    sym = m + m.T
    lam, v, ok = power_iteration(sym, iters=10000)
    ref = np.linalg.eigvalsh(sym)
    assert ok and abs(abs(lam) - np.abs(ref).max()) < 1e-6


if __name__ == "__main__":
    check()
    print("M07: all checks passed")
