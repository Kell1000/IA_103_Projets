# M06 — Rank and the Nature of a System's Solutions

[← Matrices](../README.md) · [Solution](../Solutions/M06_L3_rank_and_solution_sets.py)

## Category
Matrices — Systems of equations

## Difficulty
Advanced — **Level 3**

## Objective
Use ranks (Rouché–Capelli) to decide, **before solving**, whether a system has zero, one or
infinitely many solutions — and describe the infinite case with free parameters.

## Problem Statement
1. Write `rref(M)` returning the *reduced* row-echelon form and the list of pivot columns.
2. Write `classify(A, b)` returning `"none"`, `"unique"` or `"infinite"` using
   rank(A) and rank([A | b]).
3. For the infinite case, write `general_solution(A, b)` returning a particular solution
   `x_p` and a list of direction vectors `N` (a basis of the null space) such that every
   solution is `x_p + Σ tᵢ Nᵢ`.
4. Classify and solve:
   - a) `x + y + z = 6`, `2x − y + z = 3`, `x + 2y − z = 2`
   - b) `x + 2y = 3`, `2x + 4y = 7`
   - c) `x + y + z = 1`, `2x + 2y + 2z = 2`
   - d) 3 equations, 2 unknowns: `x + y = 2`, `x − y = 0`, `2x + y = 3`
5. **Interpretation.** In (c), what geometric object is the set of solutions? How many free
   parameters, and why is that number n − rank(A)?

## Example
```
Input:  classify([[1, 2], [2, 4]], [3, 7])
Output: "none"
```

## Hints
<details><summary>Hint 1</summary>In RREF each pivot is 1 and is the only non-zero entry of its column.</details>
<details><summary>Hint 2</summary>A row <code>[0 0 … 0 | c]</code> with c ≠ 0 reads "0 = c": inconsistent.</details>
<details><summary>Hint 3</summary>Non-pivot columns are free variables: set one to 1, the others to 0, and read the pivot variables.</details>

## Mathematical Reasoning (think first)
Why can adding the column b to A increase the rank by at most 1? What does it mean when it
does?

## Solution
[`../Solutions/M06_L3_rank_and_solution_sets.py`](../Solutions/M06_L3_rank_and_solution_sets.py)

## Complexity Analysis
RREF of an m×n matrix?

## Edge Cases
- more equations than unknowns (overdetermined), fewer (underdetermined), the zero system,
  near-zero pivots (use a tolerance).

## Challenge
For overdetermined inconsistent systems like (d) slightly perturbed, there is no exact
solution — find the **least-squares** one with `np.linalg.lstsq` and connect it to
[M08](M08_L4_linear_regression_normal_equations.md).
