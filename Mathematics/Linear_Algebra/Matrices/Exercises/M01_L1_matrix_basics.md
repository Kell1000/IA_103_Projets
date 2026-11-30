# M01 — Matrix Basics: Shape, Addition, Scaling, Transpose

[← Matrices](../README.md) · [Solution](../Solutions/M01_L1_matrix_basics.py)

## Category
Matrices

## Difficulty
Beginner — **Level 1**

## Objective
Represent matrices as lists of lists, validate their shape, and implement the entry-wise
operations and the transpose.

## Problem Statement
Implement with **plain Python** (no NumPy):

1. `shape(A)` → `(rows, cols)`; raise `ValueError` if rows have different lengths ("ragged").
2. `mat_add(A, B)`, `mat_scale(c, A)`, `transpose(A)`.
3. A school records grades of 3 students (rows) in 2 subjects (columns) for two exams:
   `T1 = [[12, 15], [9, 11], [17, 14]]`, `T2 = [[14, 13], [10, 12], [16, 18]]`.
   Compute the matrix of **average** grades using only your functions.
4. Check on an example that (A + B)ᵀ = Aᵀ + Bᵀ and (Aᵀ)ᵀ = A.

## Example
```
Input:  transpose([[1, 2, 3], [4, 5, 6]])
Output: [[1, 4], [2, 5], [3, 6]]
Input:  shape([[1, 2], [3]])
Output: ValueError
```

## Hints
<details><summary>Hint 1</summary><code>zip(*A)</code> groups the i-th elements of every row.</details>
<details><summary>Hint 2</summary>Average = ½ · (T1 + T2).</details>

## Mathematical Reasoning (think first)
If A has shape (m, n), what is the shape of Aᵀ? When can you compute A + Aᵀ?

## Solution
[`../Solutions/M01_L1_matrix_basics.py`](../Solutions/M01_L1_matrix_basics.py)

## Complexity Analysis
Each operation on an m×n matrix?

## Edge Cases
- empty matrix `[]`, matrix with empty rows `[[]]`, ragged rows, 1×1 matrix, row vs column vector.

## Challenge
Write `is_symmetric(A)` and prove that A + Aᵀ is always symmetric for a square A.
