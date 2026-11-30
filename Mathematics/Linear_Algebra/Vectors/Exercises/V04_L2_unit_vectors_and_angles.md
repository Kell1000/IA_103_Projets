# V04 — Unit Vectors and Angles

[← Vectors](../README.md) · [Solution](../Solutions/V04_L2_unit_vectors_and_angles.py)

## Category
Vectors

## Difficulty
Intermediate — **Level 2**

## Objective
Normalise vectors, compute angles robustly, and handle floating-point traps.

## Problem Statement
1. `normalize(u)` returns the unit vector of `u`. It must raise `ValueError` for the zero
   vector.
2. `angle_deg(u, v)` returns the angle between `u` and `v` in degrees.
3. Compute `angle_deg([1.1, 2.2, 3.3], [1.1, 2.2, 3.3])`. A naive implementation crashes with
   `ValueError: math domain error` although the answer is obviously 0°. Explain why and fix it.
4. A drone flies with velocity `(3, 4, 0)` m/s. The wind blows along `(-1, 0, 0)`.
   Is the wind mostly a headwind or a crosswind? Answer with the angle and justify the
   threshold you use.
5. Classify the pairs `([2, 3], [-3, 2])`, `([1, 2], [2, 4])`, `([1, 0], [-1, 0.1])` as
   orthogonal, parallel (same direction), or nearly opposite.

## Example
```
Input:  normalize([3, 4])
Output: [0.6, 0.8]
Input:  angle_deg([1, 0], [0, 1])
Output: 90.0
```

## Hints
<details><summary>Hint 1</summary>cos θ = u·v / (‖u‖‖v‖).</details>
<details><summary>Hint 2</summary>Rounding can produce cos θ = 1.0000000000000002, outside the domain of <code>acos</code>.</details>
<details><summary>Hint 3</summary>Clamp the cosine into [−1, 1] before calling <code>acos</code>.</details>

## Mathematical Reasoning (think first)
- Why does a unit vector have norm exactly 1? Show ‖u/‖u‖‖ = 1.
- An angle of 90° is equivalent to which value of the dot product?

## Solution
[`../Solutions/V04_L2_unit_vectors_and_angles.py`](../Solutions/V04_L2_unit_vectors_and_angles.py)

## Complexity Analysis
Time and space of `angle_deg` for vectors of size n?

## Edge Cases
- zero vector, nearly-identical vectors, exactly opposite vectors (180°), very large values.

## Challenge
Compare with `math.atan2(‖u × v‖, u·v)` in 3-D, which is more accurate for tiny angles.
Measure the difference on `u = (1, 0, 0)`, `v = (1, 1e-9, 0)`.
