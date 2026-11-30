# V02 — Dot Product and Norms

[← Vectors](../README.md) · [Solution](../Solutions/V02_L1_dot_product_and_norms.py)

## Category
Vectors

## Difficulty
Beginner — **Level 1**

## Objective
Compute the dot product and the L1, L2 and L∞ norms, and understand *which* norm answers
*which* real question.

## Problem Statement
1. Implement `dot(u, v)`, `norm_l1(u)`, `norm_l2(u)` and `norm_inf(u)` without NumPy.
   `norm_l2` must be written **using `dot`**.
2. A delivery robot moves in a city with a perfect street grid. Its displacement from the
   depot is `d = (3, -4)` blocks.
   - How many blocks does it actually drive? (Which norm?)
   - How far is it "as the crow flies"? (Which norm?)
   - The robot can move along x and y **simultaneously** at the same speed (like a chess
     king). How many time steps does the trip take? (Which norm?)
3. Prove numerically on 3 random pairs that |u·v| ≤ ‖u‖₂‖v‖₂ (Cauchy–Schwarz).

## Example
```
Input:  dot([1, 2, 3], [4, -5, 6])
Output: 12

Input:  norm_l1([3, -4]), norm_l2([3, -4]), norm_inf([3, -4])
Output: 7, 5.0, 4
```

## Hints
<details><summary>Hint 1</summary>L2 norm = square root of the dot product of the vector with itself.</details>
<details><summary>Hint 2</summary>Negative components: all three norms use absolute values (or squares).</details>
<details><summary>Hint 3</summary>King move: you need as many steps as the <em>largest</em> coordinate.</details>

## Mathematical Reasoning (think first)
- Why is ‖u‖∞ ≤ ‖u‖₂ ≤ ‖u‖₁ always true? Try u = (1, 0) and u = (1, 1).
- What does dot(u, v) = 0 mean geometrically?

## Solution
[`../Solutions/V02_L1_dot_product_and_norms.py`](../Solutions/V02_L1_dot_product_and_norms.py)

## Complexity Analysis
Time and space for each function, for a vector of size n?

## Edge Cases
- zero vector, empty vector (`norm_inf([])`?), negative components, different lengths in `dot`.

## Challenge
Implement the general p-norm `(Σ|uᵢ|ᵖ)^(1/p)` and show numerically that it tends to the L∞
norm when p → ∞.
