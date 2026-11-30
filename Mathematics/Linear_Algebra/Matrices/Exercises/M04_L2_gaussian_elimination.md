# M04 — Solving Linear Systems With Gaussian Elimination

[← Matrices](../README.md) · [Solution](../Solutions/M04_L2_gaussian_elimination.py)

## Category
Matrices — Systems of equations

## Difficulty
Intermediate — **Level 2**

## Objective
Implement Gaussian elimination with partial pivoting and back-substitution, and understand
why pivoting is needed.

## Problem Statement
1. Write `solve(A, b)` for a square system Ax = b: forward elimination with **partial
   pivoting**, then back-substitution. Raise `ValueError` if the matrix is singular.
2. **Modelling.** A café sells three menus. Customer receipts:
   - 2 coffees + 1 croissant + 1 juice = 10.0 €
   - 1 coffee + 2 croissants = 6.5 €
   - 1 coffee + 1 croissant + 2 juices = 10.5 €

   Write the system, solve it, and verify the answer by substitution.
3. **Why pivot?** Solve
   ```
   1e-17·x + y = 1
       x  + y = 2
   ```
   once *without* pivoting (always use the diagonal element) and once *with* pivoting.
   Compare with the exact solution x ≈ 1, y ≈ 1. Explain what went wrong.

## Example
```
Input:  solve([[2, 1], [1, 3]], [3, 5])
Output: [0.8, 1.4]
```

## Hints
<details><summary>Hint 1</summary>Work on the augmented matrix [A | b] so that every row operation is applied to b too.</details>
<details><summary>Hint 2</summary>Back-substitution goes from the last row upwards: xᵢ = (bᵢ − Σⱼ>ᵢ aᵢⱼxⱼ) / aᵢᵢ.</details>
<details><summary>Hint 3</summary>Without pivoting, you compute 1 − 1e17 in floating point. How many digits are left?</details>

## Mathematical Reasoning (think first)
Why do row operations not change the set of solutions?

## Solution
[`../Solutions/M04_L2_gaussian_elimination.py`](../Solutions/M04_L2_gaussian_elimination.py)

## Complexity Analysis
Forward elimination and back-substitution for n unknowns?

## Edge Cases
- zero on the diagonal at the start (needs a swap), singular matrix, 1×1 system.

## Challenge
Reuse the elimination to solve AX = B for **several** right-hand sides at once. Why is this
cheaper than calling `solve` k times? (This is the idea of the LU decomposition.)
