# P06 — A `Vector` Class With Operator Overloading

[← Python](../../README.md) · [Solution](../Solutions/P06_L3_vector_class_oop.py)

## Category
Python — OOP (connects to [Vectors](../../../Mathematics/Linear_Algebra/Vectors/README.md))

## Difficulty
Advanced — **Level 3**

## Objective
Design a small, correct, immutable class whose operators behave like the mathematics, and
understand Python's data model (`__add__`, `__rmul__`, `__eq__`, `__hash__`…).

## Problem Statement
Implement `Vector` such that:

```python
u = Vector(3, 4)
v = Vector(1, -2)
u + v          # Vector(4, 2)
u - v          # Vector(2, 6)
2 * u, u * 2   # Vector(6, 8) both ways
u @ v          # dot product → -5
abs(u)         # Euclidean norm → 5.0
-u             # Vector(-3, -4)
u == Vector(3.0, 4.0)       # True
u.is_close(Vector(3, 4 + 1e-12))   # True
len(u), u[0], list(u)       # 2, 3, [3, 4]
repr(u)        # 'Vector(3, 4)'
u.normalized() # Vector(0.6, 0.8)
u.angle_deg(v) # angle in degrees
```

Requirements:
1. Vectors are **immutable** (store a tuple; no setter). Why does that matter for using them
   as dictionary keys?
2. Operations between vectors of different dimensions raise `ValueError`.
3. `u * v` between two vectors must raise `TypeError` (ambiguous: use `@`).
4. `Vector()` with no component raises `ValueError`.
5. `__eq__` and `__hash__` must be consistent.

## Example
```
Input:  Vector(1, 2, 3) @ Vector(4, 5, 6)
Output: 32
```

## Hints
<details><summary>Hint 1</summary>Return <code>NotImplemented</code> (not raise) from <code>__mul__</code> when the other operand is not a number — Python will then try <code>__rmul__</code> of the other object.</details>
<details><summary>Hint 2</summary><code>__hash__</code> can be <code>hash(self._coords)</code>. Two equal objects must have equal hashes.</details>
<details><summary>Hint 3</summary><code>__iter__</code> + <code>__len__</code> + <code>__getitem__</code> make your class usable with <code>list()</code>, unpacking and <code>zip</code>.</details>

## Mathematical Reasoning (think first)
Which vector-space axioms (commutativity of +, distributivity of scalar ×…) can you turn into
automatic tests?

## Solution
[`../Solutions/P06_L3_vector_class_oop.py`](../Solutions/P06_L3_vector_class_oop.py)

## Complexity Analysis
Cost of each operation for dimension n? Why is this class much slower than NumPy for large n?

## Edge Cases
- different dimensions, zero vector (normalisation), mixing ints and floats, `0 * u`.

## Challenge
Write property-based tests with random vectors that check the axioms: u + v = v + u,
c(u + v) = cu + cv, |u·v| ≤ ‖u‖‖v‖, ‖u + v‖ ≤ ‖u‖ + ‖v‖.
