# V06 — Testing Linear Independence

[← Vectors](../README.md) · [Solution](../Solutions/V06_L3_linear_independence.py)

## Category
Vectors

## Difficulty
Advanced — **Level 3** (combining concepts)

## Objective
Decide whether a family of vectors is linearly independent by **row reduction**, and find an
explicit dependency when there is one.

## Problem Statement
1. Write `rank(vectors, tol=1e-10)` that row-reduces the vectors (as rows) and counts the
   non-zero pivots. Do **not** use `np.linalg.matrix_rank`.
2. Write `is_independent(vectors)`.
3. Decide (with your function **and** by reasoning without it when possible):
   - a) `(1, 2, 3), (4, 5, 6), (7, 8, 9)`
   - b) `(1, 0, 0), (1, 1, 0), (1, 1, 1)`
   - c) `(1, 2), (3, 4), (5, 6)` — answer this one **without computing anything**.
   - d) `(2, 4, 6, 8), (1, 2, 3, 4)`
4. For family a), find coefficients `c₁, c₂, c₃` (not all zero) with c₁v₁ + c₂v₂ + c₃v₃ = 0.
5. **Data science.** A dataset has the columns `price_HT`, `VAT = 0.2·price_HT`,
   `price_TTC = price_HT + VAT`. Explain why a linear regression using these three columns as
   features is ill-posed.

## Example
```
Input:  rank([[1, 2], [2, 4]])
Output: 1
Input:  is_independent([[1, 0], [0, 1]])
Output: True
```

## Hints
<details><summary>Hint 1</summary>Gaussian elimination does not change the span of the rows, hence not the rank.</details>
<details><summary>Hint 2</summary>Pick the largest pivot in absolute value in each column (partial pivoting) and compare with a tolerance, never with <code>== 0</code>.</details>
<details><summary>Hint 3</summary>For a): look at v₂ − v₁ and v₃ − v₂.</details>

## Mathematical Reasoning (think first)
Why are k vectors in ℝⁿ with k > n *always* dependent? What is the maximum possible rank?

## Solution
[`../Solutions/V06_L3_linear_independence.py`](../Solutions/V06_L3_linear_independence.py)

## Complexity Analysis
Row reduction of k vectors of size n?

## Edge Cases
- empty family, family containing the zero vector, nearly dependent vectors (`1e-12` noise).

## Challenge
Return a **basis** of the span (the independent rows found) and the dimension of the span.
