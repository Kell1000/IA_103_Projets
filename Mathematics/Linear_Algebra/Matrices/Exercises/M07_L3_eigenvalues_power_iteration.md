# M07 — Eigenvalues, Eigenvectors and Power Iteration

[← Matrices](../README.md) · [Solution](../Solutions/M07_L3_eigenvalues_power_iteration.py)

## Category
Matrices — Eigenvalues & eigenvectors

## Difficulty
Advanced — **Level 3**

## Objective
Find eigenvalues analytically (2×2) and numerically (power iteration), verify Av = λv, and
use the dominant eigenvector to predict the long-term behaviour of a system.

## Problem Statement
1. `eig_2x2(A)`: eigenvalues of a 2×2 matrix from λ² − tr(A)λ + det(A) = 0. Return complex
   numbers when the discriminant is negative.
2. `power_iteration(A, iters, tol)`: dominant eigenvalue and unit eigenvector.
3. Check `A v ≈ λ v` for `A = [[2, 1], [1, 2]]`. Interpret the eigenvectors geometrically.
4. What are the eigenvalues of the rotation by 90°, `[[0, −1], [1, 0]]`? Why does power
   iteration fail on it?
5. **Markov chain.** Each month, 90 % of the clients of operator *A* stay and 10 % switch to
   *B*; 20 % of *B*'s clients switch to *A* and 80 % stay. Write the transition matrix `T`
   (columns sum to 1) and find the **long-term market shares** — the eigenvector of
   eigenvalue 1. Does the result depend on today's market shares?

## Example
```
Input:  eig_2x2([[2, 1], [1, 2]])
Output: (3.0, 1.0)
```

## Hints
<details><summary>Hint 1</summary>λ = (tr ± √(tr² − 4·det)) / 2. Use <code>cmath.sqrt</code> for the negative case.</details>
<details><summary>Hint 2</summary>Power iteration: v ← Av / ‖Av‖. The Rayleigh quotient λ ≈ vᵀAv estimates the eigenvalue.</details>
<details><summary>Hint 3</summary>Market shares must sum to 1: normalise the eigenvector by the sum of its entries, not by its norm.</details>

## Mathematical Reasoning (think first)
Write v₀ = c₁v₁ + c₂v₂ in the eigenvector basis. What is Aᵏv₀? Which term dominates when k
grows, and under which condition on |λ₁| and |λ₂|?

## Solution
[`../Solutions/M07_L3_eigenvalues_power_iteration.py`](../Solutions/M07_L3_eigenvalues_power_iteration.py)

## Complexity Analysis
One iteration costs? How does the number of iterations depend on |λ₂ / λ₁|?

## Edge Cases
- complex eigenvalues, two eigenvalues of equal magnitude (±λ), a starting vector orthogonal
  to the dominant eigenvector, the zero matrix.

## Challenge
PageRank is the same computation on the link matrix of the web. Build a 4-page graph,
add the damping factor 0.85, and rank the pages.
