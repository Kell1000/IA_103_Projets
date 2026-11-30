"""P06 — A Vector Class With Operator Overloading (solution).

Design reasoning
----------------
* Immutability: coordinates are a tuple and there is no setter. An object
  used as a dict key must keep the same hash forever; a mutable vector could
  change after insertion and become unreachable in the dict.
* __eq__/__hash__ consistency: equal vectors hash equally because both use
  the coordinate tuple (and 3 == 3.0 and hash(3) == hash(3.0) in Python).
* Returning NotImplemented from __mul__ lets Python try the other operand's
  __rmul__, which is how `2 * u` works (int.__mul__ fails, then
  Vector.__rmul__ is called).
* `u * v` is refused (TypeError) because it is ambiguous (dot? element-wise?);
  `@` is the dot product, as in NumPy.

Complexity
----------
every operation O(n) — but each element goes through the Python interpreter,
whereas NumPy runs a C loop on contiguous memory (≈ 50–100× faster for big n).

Edge cases
----------
different dimensions → ValueError; Vector() → ValueError; normalising the
zero vector → ValueError; 0 * u → zero vector.
"""

from __future__ import annotations

import math
import numbers
from typing import Iterator


class Vector:
    __slots__ = ("_coords",)

    def __init__(self, *coords: float) -> None:
        if not coords:
            raise ValueError("a vector needs at least one component")
        if not all(isinstance(c, numbers.Real) for c in coords):
            raise TypeError("components must be real numbers")
        object.__setattr__(self, "_coords", tuple(coords))

    def __setattr__(self, name, value):
        raise AttributeError("Vector is immutable")

    # --- container protocol -------------------------------------------------
    def __len__(self) -> int:
        return len(self._coords)

    def __getitem__(self, i: int) -> float:
        return self._coords[i]

    def __iter__(self) -> Iterator[float]:
        return iter(self._coords)

    def __repr__(self) -> str:
        return f"Vector({', '.join(repr(c) for c in self._coords)})"

    # --- comparison ----------------------------------------------------------
    def __eq__(self, other: object) -> bool:
        return isinstance(other, Vector) and self._coords == other._coords

    def __hash__(self) -> int:
        return hash(self._coords)

    def is_close(self, other: "Vector", tol: float = 1e-9) -> bool:
        self._same_dim(other)
        return all(math.isclose(a, b, rel_tol=tol, abs_tol=tol) for a, b in zip(self, other))

    # --- arithmetic ----------------------------------------------------------
    def _same_dim(self, other: "Vector") -> None:
        if len(self) != len(other):
            raise ValueError(f"dimension mismatch: {len(self)} vs {len(other)}")

    def __add__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        self._same_dim(other)
        return Vector(*(a + b for a, b in zip(self, other)))

    def __neg__(self) -> "Vector":
        return Vector(*(-a for a in self))

    def __sub__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        return self + (-other)

    def __mul__(self, c: float) -> "Vector":
        if isinstance(c, Vector):
            raise TypeError("ambiguous Vector * Vector: use @ for the dot product")
        if not isinstance(c, numbers.Real):
            return NotImplemented
        return Vector(*(c * a for a in self))

    __rmul__ = __mul__

    def __matmul__(self, other: "Vector") -> float:
        if not isinstance(other, Vector):
            return NotImplemented
        self._same_dim(other)
        return sum(a * b for a, b in zip(self, other))

    def __abs__(self) -> float:
        return math.sqrt(self @ self)

    def normalized(self) -> "Vector":
        n = abs(self)
        if n == 0:
            raise ValueError("cannot normalise the zero vector")
        return Vector(*(a / n for a in self))

    def angle_deg(self, other: "Vector") -> float:
        cos = (self @ other) / (abs(self) * abs(other))
        return math.degrees(math.acos(max(-1.0, min(1.0, cos))))


def check() -> None:
    import random
    u, v = Vector(3, 4), Vector(1, -2)
    assert u + v == Vector(4, 2) and u - v == Vector(2, 6)
    assert 2 * u == u * 2 == Vector(6, 8) and u @ v == -5 and abs(u) == 5.0
    assert -u == Vector(-3, -4) and u == Vector(3.0, 4.0)
    assert u.is_close(Vector(3, 4 + 1e-12))
    assert (len(u), u[0], list(u)) == (2, 3, [3, 4]) and repr(u) == "Vector(3, 4)"
    assert u.normalized() == Vector(0.6, 0.8)
    assert abs(Vector(1, 0).angle_deg(Vector(0, 1)) - 90) < 1e-12
    assert Vector(1, 2, 3) @ Vector(4, 5, 6) == 32
    assert 0 * u == Vector(0, 0)
    assert {Vector(1, 2): "a"}[Vector(1.0, 2.0)] == "a"
    for bad, exc in [(lambda: u + Vector(1, 2, 3), ValueError), (lambda: u * v, TypeError),
                     (lambda: Vector(), ValueError), (lambda: Vector(0, 0).normalized(), ValueError),
                     (lambda: setattr(u, "_coords", (0, 0)), AttributeError),
                     (lambda: u * "a", TypeError)]:
        try:
            bad()
        except exc:
            pass
        else:
            raise AssertionError(exc)
    rng = random.Random(0)
    for _ in range(200):
        a = Vector(*(rng.uniform(-10, 10) for _ in range(3)))
        b = Vector(*(rng.uniform(-10, 10) for _ in range(3)))
        c = rng.uniform(-5, 5)
        assert (a + b).is_close(b + a)
        assert (c * (a + b)).is_close(c * a + c * b)
        assert abs(a @ b) <= abs(a) * abs(b) + 1e-9
        assert abs(a + b) <= abs(a) + abs(b) + 1e-9


if __name__ == "__main__":
    check()
    print("P06: all checks passed")
