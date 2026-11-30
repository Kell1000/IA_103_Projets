# M02 — Matrix Multiplication From Scratch

[← Matrices](../README.md) · [Solution](../Solutions/M02_L1_matrix_multiplication.py)

## Category
Matrices

## Difficulty
Beginner — **Level 1**

## Objective
Master the row-by-column rule, the shape rule, and the fact that AB ≠ BA.

## Problem Statement
1. Implement `matmul(A, B)` with three nested loops. Raise `ValueError` when the inner
   dimensions do not match.
2. A bakery sells 3 products. `Q` (2×3) gives the quantities sold on Saturday and Sunday;
   `P` (3×2) gives for each product its *price* and its *cost*:
   ```
   Q = [[30, 12, 5],        P = [[1.2, 0.5],
        [25, 20, 8]]             [2.5, 1.1],
                                 [9.0, 4.0]]
   ```
   What does each entry of `Q @ P` mean? Compute the profit of each day using one more matrix
   product (hint: a 2×1 vector).
3. Find two 2×2 matrices with AB ≠ BA. Then find a pair where AB = BA.
4. Show numerically that `A * B` (NumPy) and `A @ B` differ, and explain each.

## Example
```
Input:  matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]])
Output: [[19, 22], [43, 50]]
```

## Hints
<details><summary>Hint 1</summary>Entry (i, j) = Σₖ A[i][k]·B[k][j]. Which index runs over the shared dimension?</details>
<details><summary>Hint 2</summary>Profit = price − cost. Which vector v gives Q·P·v = revenue − cost?</details>
<details><summary>Hint 3</summary>Every matrix commutes with the identity and with its own powers.</details>

## Mathematical Reasoning (think first)
If A is (m, n) and B is (n, p), how many multiplications does `matmul` perform?

## Solution
[`../Solutions/M02_L1_matrix_multiplication.py`](../Solutions/M02_L1_matrix_multiplication.py)

## Complexity Analysis
Time and space of the naive algorithm for n×n matrices?

## Edge Cases
- incompatible shapes, 1×n times n×1 (a dot product!), n×1 times 1×n (outer product),
  identity matrix.

## Challenge
Time your `matmul` against `np.matmul` for n = 50, 100, 200. Does doubling n multiply the
time of your version by ≈ 8? Why?
