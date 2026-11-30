# V07 — Basis, Coordinates and Gram–Schmidt

[← Vectors](../README.md) · [Solution](../Solutions/V07_L3_basis_and_gram_schmidt.py)

## Category
Vectors

## Difficulty
Advanced — **Level 3**

## Objective
Understand that coordinates depend on the chosen basis, and build an orthonormal basis that
makes coordinates trivial to compute.

## Problem Statement
Let `B = {b₁ = (1, 1, 0), b₂ = (1, 0, 1), b₃ = (0, 1, 1)}`.

1. Show that B is a basis of ℝ³ (re-use V06).
2. Find the coordinates `(c₁, c₂, c₃)` of `v = (2, 3, 5)` in B, i.e. c₁b₁ + c₂b₂ + c₃b₃ = v.
   Write `coordinates(v, basis)` (you may use `np.linalg.solve`; explain what system you solve).
3. Implement `gram_schmidt(vectors)` returning an orthonormal family spanning the same space.
   Drop vectors that are (numerically) dependent on the previous ones.
4. With the orthonormal basis `E = gram_schmidt(B)`, compute the coordinates of `v` using
   **only dot products**. Why does that work here but not with B?
5. Apply `gram_schmidt` to `[(1, 2, 3), (2, 4, 6), (0, 1, 0)]`. How many vectors come out?
   What is the dimension of the span?

## Example
```
Input:  coordinates([1, 1, 0], B)
Output: [1, 0, 0]
```

## Hints
<details><summary>Hint 1</summary>Put the basis vectors as <strong>columns</strong> of a matrix P: then P·c = v.</details>
<details><summary>Hint 2</summary>Gram–Schmidt: from each vector subtract its projections on the previously built unit vectors (V05), then normalise (V04).</details>
<details><summary>Hint 3</summary>If what remains after subtracting has norm ≈ 0, the vector was dependent: skip it.</details>

## Mathematical Reasoning (think first)
If eᵢ·eⱼ = 0 for i ≠ j and eᵢ·eᵢ = 1, take the dot product of v = Σ cⱼeⱼ with eᵢ. What remains?

## Solution
[`../Solutions/V07_L3_basis_and_gram_schmidt.py`](../Solutions/V07_L3_basis_and_gram_schmidt.py)

## Complexity Analysis
Gram–Schmidt on k vectors of ℝⁿ?

## Edge Cases
- dependent input vectors, a zero vector in the input, nearly parallel vectors (numerical
  loss of orthogonality).

## Challenge
Classical Gram–Schmidt loses orthogonality on ill-conditioned inputs. Implement the
**modified** version and compare max |eᵢ·eⱼ| (i≠j) on the vectors
`(1, ε, 0, 0), (1, 0, ε, 0), (1, 0, 0, ε)` with ε = 1e-8.
