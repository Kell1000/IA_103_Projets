# M03 — The Determinant: Two Algorithms and a Meaning

[← Matrices](../README.md) · [Solution](../Solutions/M03_L2_determinant.py)

## Category
Matrices

## Difficulty
Intermediate — **Level 2**

## Objective
Compute determinants in two ways, compare their complexity, and interpret det as an
area/volume scaling factor.

## Problem Statement
1. `det_cofactor(A)`: recursive Laplace (cofactor) expansion along the first row.
2. `det_elimination(A)`: reduce to an upper-triangular matrix with row operations, keeping
   track of row swaps; det = ± product of the diagonal.
3. Count how many multiplications each method needs for n = 3, 6, 9 (instrument your code
   or derive a formula). Which one would you use for n = 20?
4. **Geometry.** The unit square is mapped by A = [[2, 1], [0, 3]]. What is the area of the
   image? Same question for A = [[1, 2], [2, 4]] — interpret the result.
5. Without computing: what is det(2A) for a 3×3 matrix A with det A = 5? What is det(Aᵀ)?

## Example
```
Input:  det_cofactor([[1, 2], [3, 4]])
Output: -2
Input:  det_elimination([[0, 1], [1, 0]])
Output: -1.0          # a single row swap
```

## Hints
<details><summary>Hint 1</summary>det A = Σⱼ (−1)ʲ · A[0][j] · det(minor(0, j)).</details>
<details><summary>Hint 2</summary>Adding a multiple of a row to another does <em>not</em> change det; swapping two rows flips its sign.</details>
<details><summary>Hint 3</summary>Scaling one row by c multiplies det by c; 2A scales <em>every</em> row.</details>

## Mathematical Reasoning (think first)
Why does a matrix with two proportional rows have determinant 0, geometrically?

## Solution
[`../Solutions/M03_L2_determinant.py`](../Solutions/M03_L2_determinant.py)

## Complexity Analysis
Cofactor expansion vs elimination?

## Edge Cases
- 1×1 and empty matrices, a zero pivot that needs a swap, singular matrices, non-square input.

## Challenge
Use the **sign** of a 2×2 determinant to decide whether point C lies to the left or the right
of the directed line A → B (a building block of computational geometry).
