"""S09 — Covariance, Pearson and Spearman Correlation (solution).

Mathematical reasoning
----------------------
With centred vectors u = x - x̄, v = y - ȳ: r = u·v / (||u|| ||v||) = cos(u, v).
Cauchy–Schwarz ⇒ |r| ≤ 1, with equality iff v = c·u, i.e. y = a + b x exactly.

Traps:
a) y = eˣ: Pearson ≈ 0.72 (far from linear), Spearman = 1 (perfectly monotonic).
b) y = x² on a symmetric range: Pearson = 0 and Spearman = 0, yet y is a
   function of x. Correlation only detects linear (Pearson) or monotonic
   (Spearman) relations.
c) the zig-zag data have r ≈ 0.94; one extreme point (30, -20) makes Pearson
   negative (≈ -0.75), while Spearman stays positive (≈ 0.45): ranks bound
   the influence of an outlier.

Units: cov(ax+b, y) = a cov(x, y) and sd(ax+b) = |a| sd(x)
⇒ r(ax+b, y) = sign(a) r(x, y).

Causation: (1) confounders — JobLevel and Age drive both experience and pay
(see M08); (2) observational data, no randomisation; also possible selection
effects (people who stay long are those who were well paid).

Complexity
----------
Pearson O(n); Spearman O(n log n) for ranking.

Edge cases
----------
std = 0 → ValueError; ties → average ranks; n = 2 → |r| = 1 always.
"""

from __future__ import annotations

import math
from pathlib import Path


def _mean(v):
    return sum(v) / len(v)


def covariance(x, y) -> float:
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("need two sequences of equal length ≥ 2")
    mx, my = _mean(x), _mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (len(x) - 1)


def pearson(x, y) -> float:
    sx, sy = math.sqrt(covariance(x, x)), math.sqrt(covariance(y, y))
    if sx == 0 or sy == 0:
        raise ValueError("correlation undefined for a constant variable")
    return covariance(x, y) / (sx * sy)


def rank(values) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(x, y) -> float:
    return pearson(rank(x), rank(y))


def top_correlated_pairs(k: int = 5) -> list[tuple[str, str, float]]:
    import numpy as np
    import pandas as pd
    repo = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
    df = pd.read_csv(repo / "Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv")
    num = df.select_dtypes("number")
    num = num.loc[:, num.std() > 0].drop(columns=["EmployeeNumber"])
    z = ((num - num.mean()) / num.std()).to_numpy()
    c = z.T @ z / (len(z) - 1)
    cols = list(num.columns)
    pairs = [(cols[i], cols[j], float(c[i, j]))
             for i in range(len(cols)) for j in range(i + 1, len(cols))]
    return sorted(pairs, key=lambda t: -abs(t[2]))[:k]


def check() -> None:
    assert rank([10, 20, 20, 30]) == [1.0, 2.5, 2.5, 4.0]
    assert abs(pearson([1, 2, 3], [2, 4, 6]) - 1) < 1e-12
    x = [1.0, 4.0, 2.0, 8.0]
    y = [3.0, 1.0, 5.0, 2.0]
    u = [a - _mean(x) for a in x]
    v = [b - _mean(y) for b in y]
    cos = sum(a * b for a, b in zip(u, v)) / math.sqrt(sum(a * a for a in u) * sum(b * b for b in v))
    assert abs(pearson(x, y) - cos) < 1e-12
    xs = list(range(1, 11))
    ex = [math.exp(t) for t in xs]
    assert pearson(xs, ex) < 0.75 and abs(spearman(xs, ex) - 1) < 1e-12
    sym = list(range(-5, 6))
    assert abs(pearson(sym, [t * t for t in sym])) < 1e-12
    zig = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
    assert pearson(xs, zig) > 0.9
    assert pearson(xs + [30], zig + [-20]) < 0 < spearman(xs + [30], zig + [-20])
    assert abs(pearson([100 * t + 3 for t in x], y) - pearson(x, y)) < 1e-12
    assert abs(covariance([100 * t for t in x], y) - 100 * covariance(x, y)) < 1e-9
    assert abs(pearson([1, 2], [5, 3]) + 1) < 1e-12
    try:
        pearson([1, 1, 1], [1, 2, 3])
    except ValueError:
        pass
    else:
        raise AssertionError
    try:
        import numpy as np
        from scipy import stats
        rng = np.random.default_rng(0)
        a, b = rng.integers(0, 5, 40).tolist(), rng.integers(0, 5, 40).tolist()
        assert abs(spearman(a, b) - stats.spearmanr(a, b).statistic) < 1e-12
    except ImportError:
        pass


if __name__ == "__main__":
    check()
    xs = list(range(1, 11))
    zig = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
    ex = [math.exp(t) for t in xs]
    print("exp: pearson %.3f spearman %.3f" % (pearson(xs, ex), spearman(xs, ex)))
    print("outlier: pearson %.3f spearman %.3f" % (pearson(xs + [30], zig + [-20]), spearman(xs + [30], zig + [-20])))
    for a, b, r in top_correlated_pairs():
        print(f"{a:25s} {b:25s} {r:+.3f}")
    print("S09: all checks passed")
