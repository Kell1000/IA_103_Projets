"""Distribution functions used by several solutions (S06, S07, S08, S11, S12).

You are NOT expected to write this file: in practice use `scipy.stats`.
It exists so that every solution runs with the Python standard library +
NumPy/Pandas only, and to show that p-values are ordinary numerical functions.

* normal_cdf(x)          Φ(x) via the error function.
* normal_ppf(p)          inverse of Φ (bisection, ~1e-12 accuracy).
* t_sf(t, df)            P(T > t) for Student's t (regularised incomplete beta).
* chi2_sf(x, df)         P(X > x) for the χ² distribution (regularised gamma).
"""

from __future__ import annotations

import math


def normal_cdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    return 0.5 * (1 + math.erf((x - mu) / (sigma * math.sqrt(2))))


def normal_ppf(p: float) -> float:
    if not 0 < p < 1:
        raise ValueError("p must be in (0, 1)")
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if normal_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for the incomplete beta function (Lentz's method)."""
    tiny, eps = 1e-300, 1e-15
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 1000):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1) < eps:
            break
    return h


def betainc_reg(a: float, b: float, x: float) -> float:
    """Regularised incomplete beta I_x(a, b)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    ln_front = (math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1) / (a + b + 2):
        return math.exp(ln_front) * _betacf(a, b, x) / a
    return 1 - math.exp(ln_front) * _betacf(b, a, 1 - x) / b


def t_sf(t: float, df: float) -> float:
    """P(T > t) for Student's t with df degrees of freedom."""
    x = df / (df + t * t)
    tail = 0.5 * betainc_reg(df / 2, 0.5, x)
    return tail if t >= 0 else 1 - tail


def gammainc_reg_upper(s: float, x: float) -> float:
    """Q(s, x) = Γ(s, x) / Γ(s)."""
    if x <= 0:
        return 1.0
    if x < s + 1:  # series for the lower function P
        term = total = 1 / s
        k = s
        for _ in range(10000):
            k += 1
            term *= x / k
            total += term
            if abs(term) < abs(total) * 1e-16:
                break
        return 1 - total * math.exp(-x + s * math.log(x) - math.lgamma(s))
    # continued fraction for Q (Lentz)
    tiny = 1e-300
    b = x + 1 - s
    c, d = 1 / tiny, 1 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - s)
        b += 2
        d = an * d + b
        d = 1 / (d if abs(d) > tiny else tiny)
        c = b + an / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-16:
            break
    return math.exp(-x + s * math.log(x) - math.lgamma(s)) * h


def chi2_sf(x: float, df: int) -> float:
    """P(X > x) for the χ² distribution with df degrees of freedom."""
    return gammainc_reg_upper(df / 2, x / 2)


def check() -> None:
    assert abs(normal_cdf(1.96) - 0.9750021) < 1e-6
    assert abs(normal_ppf(0.975) - 1.959964) < 1e-6
    assert abs(t_sf(2.0, 10) - 0.036694) < 1e-6
    assert abs(t_sf(-2.0, 10) - (1 - 0.036694)) < 1e-6
    assert abs(chi2_sf(3.841459, 1) - 0.05) < 1e-6
    assert abs(chi2_sf(10.0, 2) - math.exp(-5)) < 1e-12   # df = 2 closed form
    assert abs(chi2_sf(50.0, 30) - 0.012398) < 1e-5
    try:
        from scipy import stats
    except ImportError:
        return
    for t, df in [(0.3, 3), (2.5, 7.4), (14.76, 482.7), (-1.2, 50)]:
        assert abs(t_sf(t, df) - stats.t.sf(t, df)) < 1e-10 * max(1, stats.t.sf(t, df)) + 1e-14
    for x, df in [(0.5, 1), (10.796, 2), (89.04, 1), (25.0, 12)]:
        assert abs(chi2_sf(x, df) - stats.chi2.sf(x, df)) <= 1e-9 * stats.chi2.sf(x, df) + 1e-15


if __name__ == "__main__":
    check()
    print("special_functions: all checks passed")
