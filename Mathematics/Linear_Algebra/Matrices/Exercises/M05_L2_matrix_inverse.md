# M05 — Matrix Inverse With Gauss–Jordan

[← Matrices](../README.md) · [Solution](../Solutions/M05_L2_matrix_inverse.py)

## Category
Matrices

## Difficulty
Intermediate — **Level 2**

## Objective
Compute an inverse by reducing [A | I] to [I | A⁻¹], detect singular matrices, and learn when
*not* to use the inverse.

## Problem Statement
1. Implement `inverse(A)` with Gauss–Jordan elimination (partial pivoting). Raise
   `ValueError` for singular matrices.
2. Verify `A @ inverse(A) ≈ I` for `A = [[4, 7], [2, 6]]` and compare with the 2×2 formula.
3. **Cryptography toy.** A message is encoded in blocks of 2 numbers with the key
   `K = [[3, 3], [2, 5]]`: `encoded = K @ block`. The received blocks are
   `[42, 31], [84, 80]` (each as a column). Decode them (letters: 1 = A … 26 = Z).
4. Explain why `K = [[2, 4], [1, 2]]` would be a **useless** key.
5. Compare the accuracy of `inverse(A) @ b` and `solve(A, b)` on the Hilbert matrix
   Hᵢⱼ = 1/(i + j + 1) of size 10, with `b = H @ ones`. Which error is smaller?

## Example
```
Input:  inverse([[2, 0], [0, 4]])
Output: [[0.5, 0.0], [0.0, 0.25]]
```

## Hints
<details><summary>Hint 1</summary>Apply every row operation to both halves of [A | I]. Make each pivot 1, then zero the <em>whole</em> column (above and below).</details>
<details><summary>Hint 2</summary>Decoding: block = K⁻¹ @ encoded. Round to the nearest integer.</details>
<details><summary>Hint 3</summary>A key is useful only if two different messages never give the same code. What does det K = 0 imply?</details>

## Mathematical Reasoning (think first)
Why does the sequence of row operations that turns A into I turn I into A⁻¹?

## Solution
[`../Solutions/M05_L2_matrix_inverse.py`](../Solutions/M05_L2_matrix_inverse.py)

## Complexity Analysis
Gauss–Jordan on an n×n matrix?

## Edge Cases
- singular matrix, a zero first pivot, identity, ill-conditioned matrices (Hilbert).

## Challenge
Prove (AB)⁻¹ = B⁻¹A⁻¹ and verify it numerically. Why is the order reversed?
