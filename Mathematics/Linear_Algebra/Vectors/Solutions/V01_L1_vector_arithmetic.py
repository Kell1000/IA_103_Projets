"""V01 — Vector Arithmetic From Scratch (solution).

Mathematical reasoning
----------------------
Vectors of R^n are added component by component: (u + v)_i = u_i + v_i.
This only makes sense if both vectors live in the same space R^n, hence the
dimension check. Scalar multiplication stretches every component by the same
factor, so it is defined for any vector.

Subtraction is not a new operation: u - v = u + (-1)·v. Re-using `add` and
`scale` keeps one single place where the dimension rule is enforced.

A linear combination c1·v1 + ... + ck·vk is built incrementally, starting from
the zero vector of the right dimension.

Shop question: total quantities = Monday + Tuesday = [3, 3, 1];
new prices = 1.1 · [4.0, 2.5, 10.0] = [4.4, 2.75, 11.0].

Complexity
----------
add / subtract / scale : O(n) time, O(n) extra space (new list).
linear_combination     : O(k·n) time, O(n) extra space.

Edge cases
----------
different lengths -> ValueError; empty vectors -> []; zero scalar -> zero
vector; len(coeffs) != len(vectors) or no vectors -> ValueError.
"""

from __future__ import annotations


def _check_same_dim(u: list[float], v: list[float]) -> None:
    if len(u) != len(v):
        raise ValueError(f"dimension mismatch: {len(u)} vs {len(v)}")


def add(u: list[float], v: list[float]) -> list[float]:
    _check_same_dim(u, v)
    return [a + b for a, b in zip(u, v)]


def scale(c: float, u: list[float]) -> list[float]:
    return [c * a for a in u]


def subtract(u: list[float], v: list[float]) -> list[float]:
    return add(u, scale(-1, v))


def linear_combination(coeffs: list[float], vectors: list[list[float]]) -> list[float]:
    if len(coeffs) != len(vectors) or not vectors:
        raise ValueError("need as many coefficients as vectors (at least one)")
    result = [0.0] * len(vectors[0])
    for c, v in zip(coeffs, vectors):
        result = add(result, scale(c, v))
    return result


def check() -> None:
    assert add([1, 2, 3], [4, 5, 6]) == [5, 7, 9]
    assert subtract([1, 2], [1, 2]) == [0, 0]
    assert scale(0, [3, -1]) == [0, 0]
    assert scale(-2, [3, -1]) == [-6, 2]
    assert add([], []) == []
    assert linear_combination([2, -1], [[1, 0], [0, 1]]) == [2, -1]
    for bad in (lambda: add([1, 2], [1, 2, 3]),
                lambda: linear_combination([1], [[1], [2]])):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("ValueError expected")
    # shop question
    assert add([2, 0, 1], [1, 3, 0]) == [3, 3, 1]
    new_prices = scale(1.1, [4.0, 2.5, 10.0])
    assert all(abs(a - b) < 1e-9 for a, b in zip(new_prices, [4.4, 2.75, 11.0]))


if __name__ == "__main__":
    check()
    print("V01: all checks passed")
