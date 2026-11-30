"""S08 — Welch's t-Test and the Permutation Test (solution).

Mathematical reasoning
----------------------
H0: μ_A = μ_B (the method has no effect on the mean score).
H1: μ_A ≠ μ_B (two-sided).

Welch: t = (x̄_A - x̄_B) / sqrt(s_A²/n_A + s_B²/n_B), df from the
Welch–Satterthwaite formula; it does not assume equal variances (safer
default than Student's t-test). Here x̄_A = 12.92, x̄_B = 15.33,
t ≈ -3.48 (df ≈ 21.8), p ≈ 0.002 → reject H0 at 5 % (values printed by main).

Permutation test: if H0 holds (and the distributions are identical), the
labels A/B are exchangeable, so every relabelling is equally likely. The
fraction of relabellings with a difference at least as large as observed IS
the p-value — no normality assumption (but it tests "same distribution",
a slightly stronger H0). Both p-values are close (≈ 0.002 and ≈ 0.004).

Cohen's d = (x̄_B - x̄_A) / s_pooled ≈ 1.4: large effect (> 0.8).

Type I error: under H0 a test at α = 0.05 rejects ≈ 5 % of the time — that is
the definition of α. The simulation gives ≈ 0.05.

Big data: n = 200 000 per group, true difference 0.2 (d ≈ 0.013, negligible)
→ |t| ≈ 6, p ≈ 3e-10: "significant" but practically irrelevant. With enough
data everything is significant: always report the effect size and a CI.

Challenge (A/B project): p_ad = 14 423/564 577 ≈ 2.55 %, p_psa = 420/23 524 ≈
1.79 %; pooled z ≈ 7.37, p ≈ 2e-13 → significant, uplift ≈ +0.77 points
(≈ +43 % relative).

Complexity
----------
t-test O(n); permutation test O(P · n).

Edge cases
----------
both variances 0 → t undefined (ValueError); n < 2 per group → ValueError.
"""

from __future__ import annotations

import math

import numpy as np

from special_functions import normal_cdf, t_sf

METHOD_A = [12, 14, 11, 15, 13, 10, 14, 12, 16, 13, 11, 14]
METHOD_B = [14, 16, 13, 17, 15, 18, 14, 16, 15, 17, 13, 16]


def welch_t(a, b) -> tuple[float, float]:
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 2 or len(b) < 2:
        raise ValueError("each group needs at least 2 observations")
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    if va + vb == 0:
        raise ValueError("both groups have zero variance")
    t = (a.mean() - b.mean()) / math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    return float(t), float(df)


def welch_p(a, b) -> float:
    t, df = welch_t(a, b)
    return 2 * t_sf(abs(t), df)


def permutation_test(a, b, n_perm: int = 10_000, seed: int = 0) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    observed = abs(a.mean() - b.mean())
    pooled = np.concatenate([a, b])
    rng = np.random.default_rng(seed)
    perms = np.array([rng.permutation(pooled) for _ in range(n_perm)])
    diffs = np.abs(perms[:, :len(a)].mean(axis=1) - perms[:, len(a):].mean(axis=1))
    return float((np.sum(diffs >= observed - 1e-12) + 1) / (n_perm + 1))


def cohens_d(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    sp = math.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1))
                   / (len(a) + len(b) - 2))
    return float((b.mean() - a.mean()) / sp)


def type_i_error_rate(reps: int = 2000, n: int = 20, alpha: float = 0.05, seed: int = 3) -> float:
    rng = np.random.default_rng(seed)
    rejections = sum(welch_p(rng.normal(50, 10, n), rng.normal(50, 10, n)) < alpha
                     for _ in range(reps))
    return rejections / reps


def two_proportion_z(x1: int, n1: int, x2: int, n2: int) -> tuple[float, float]:
    p1, p2 = x1 / n1, x2 / n2
    p = (x1 + x2) / (n1 + n2)
    z = (p1 - p2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    return z, 2 * (1 - normal_cdf(abs(z)))


def check() -> None:
    t, df = welch_t([1, 2, 3, 4], [2, 3, 4, 5])
    assert abs(t + 1.0954) < 1e-4 and abs(df - 6.0) < 1e-9
    t, df = welch_t(METHOD_A, METHOD_B)
    p = welch_p(METHOD_A, METHOD_B)
    assert t < 0 and p < 0.01
    p_perm = permutation_test(METHOD_A, METHOD_B)
    assert p_perm < 0.01 and abs(p_perm - p) < 0.005
    assert cohens_d(METHOD_A, METHOD_B) > 0.8
    assert abs(type_i_error_rate() - 0.05) < 0.015
    rng = np.random.default_rng(11)
    big_a, big_b = rng.normal(100, 15, 200_000), rng.normal(100.2, 15, 200_000)
    assert welch_p(big_a, big_b) < 0.01 and abs(cohens_d(big_a, big_b)) < 0.05
    z, pz = two_proportion_z(14423, 564577, 420, 23524)
    assert z > 5 and pz < 1e-6
    try:
        from scipy import stats
        ref = stats.ttest_ind(METHOD_A, METHOD_B, equal_var=False)
        assert abs(ref.statistic - t) < 1e-10 and abs(ref.pvalue - p) < 1e-10
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    t, df = welch_t(METHOD_A, METHOD_B)
    print(f"means {np.mean(METHOD_A):.2f} vs {np.mean(METHOD_B):.2f}; t = {t:.3f}, df = {df:.1f}, "
          f"p = {welch_p(METHOD_A, METHOD_B):.4f}, permutation p = {permutation_test(METHOD_A, METHOD_B):.4f}, "
          f"d = {cohens_d(METHOD_A, METHOD_B):.2f}")
    print("type I error rate ≈", type_i_error_rate())
    print("A/B z-test:", two_proportion_z(14423, 564577, 420, 23524))
    print("S08: all checks passed")
