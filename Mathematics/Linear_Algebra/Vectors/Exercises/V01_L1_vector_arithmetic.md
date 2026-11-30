# V01 — Vector Arithmetic From Scratch

[← Vectors](../README.md) · [Solution](../Solutions/V01_L1_vector_arithmetic.py)

## Category
Vectors

## Difficulty
Beginner — **Level 1** (fundamentals)

## Objective
Understand that vector operations are *component-wise* and only defined for vectors of the
same dimension. Implement them without NumPy.

## Problem Statement
A shop sells 3 products. A basket is a vector of quantities, a price list is a vector of
prices.

Write, using **plain Python lists only**:

1. `add(u, v)` and `subtract(u, v)` — raise `ValueError` if the dimensions differ.
2. `scale(c, u)` — multiply every component by the scalar `c`.
3. `linear_combination(coeffs, vectors)` — compute c₁v₁ + c₂v₂ + … + c_kv_k.

Then answer: Monday's basket is `[2, 0, 1]`, Tuesday's is `[1, 3, 0]`.
Prices rise by 10 %. Using only your functions, compute the total quantities bought and the
new price vector if the old one was `[4.0, 2.5, 10.0]`.

## Example
```
Input:  add([1, 2, 3], [4, 5, 6])
Output: [5, 7, 9]

Input:  linear_combination([2, -1], [[1, 0], [0, 1]])
Output: [2, -1]
```

Starter signature:
```python
def add(u: list[float], v: list[float]) -> list[float]: ...
```

## Hints
<details><summary>Hint 1</summary>Iterate over the two lists at the same time — look up <code>zip</code>.</details>
<details><summary>Hint 2</summary><code>zip</code> silently stops at the shortest list: check lengths <em>before</em>.</details>
<details><summary>Hint 3</summary>A linear combination is a running sum: start from the zero vector and repeatedly <code>add(result, scale(c, v))</code>.</details>

## Mathematical Reasoning (think before coding)
- Why is `[1, 2] + [1, 2, 3]` not defined, whereas `2 · [1, 2, 3]` is?
- Is `subtract(u, v)` equal to `add(u, scale(-1, v))`? Use that to avoid duplicated code.

## Solution
In [`../Solutions/V01_L1_vector_arithmetic.py`](../Solutions/V01_L1_vector_arithmetic.py) —
try first!

## Complexity Analysis
What is the time and space complexity of `add` for vectors of size n? Of
`linear_combination` with k vectors of size n?

## Edge Cases
- vectors of different lengths
- empty vectors `[]`
- scalar `0` and negative scalars
- `linear_combination` with mismatching numbers of coefficients and vectors

## Challenge
Compare your functions with NumPy (`np.array(u) + np.array(v)`) on vectors of size 10⁶ using
`time.perf_counter`. Why is NumPy faster?
