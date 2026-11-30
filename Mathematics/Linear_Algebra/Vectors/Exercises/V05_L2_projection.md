# V05 — Vector Projection and Orthogonal Decomposition

[← Vectors](../README.md) · [Solution](../Solutions/V05_L2_projection.py)

## Category
Vectors

## Difficulty
Intermediate — **Level 2**

## Objective
Decompose a vector into a part *along* a direction and a part *perpendicular* to it — the
geometric heart of linear regression.

## Problem Statement
1. Write `project(b, a)` returning proj_a(b), and `decompose(b, a)` returning the pair
   `(parallel, orthogonal)` with `parallel + orthogonal == b`.
2. Verify numerically that `orthogonal · a ≈ 0`.
3. **Physics.** A 50 kg trolley is pulled with force `F = (30, 40)` N along a straight
   corridor of direction `d = (1, 0)`. Which part of the force moves the trolley? Which part
   is wasted? What fraction of the effort is useful?
4. **Data.** Two measurements `y = (2, 3, 4)` taken at three moments, and the "constant model"
   direction `1 = (1, 1, 1)`. Project `y` onto `1`. What familiar statistic do you recover in
   each coordinate? What is the length of the orthogonal part related to?

## Example
```
Input:  project([2, 3], [1, 0])
Output: [2.0, 0.0]
```

## Hints
<details><summary>Hint 1</summary>proj_a(b) = (a·b / a·a) · a. The factor (a·b / a·a) is a scalar.</details>
<details><summary>Hint 2</summary>orthogonal = b − proj_a(b).</details>
<details><summary>Hint 3</summary>For question 4, compute a·b / a·a with a = (1,1,1) by hand: what is it?</details>

## Mathematical Reasoning (think first)
Why must the projection be a multiple of `a`? Write the condition "(b − c·a) ⟂ a" and solve it
for c.

## Solution
[`../Solutions/V05_L2_projection.py`](../Solutions/V05_L2_projection.py)

## Complexity Analysis
Time and space for vectors of size n?

## Edge Cases
- projecting onto the zero vector
- `b` already parallel to `a` (orthogonal part = 0)
- `b` orthogonal to `a` (projection = 0)

## Challenge
Show that proj_a(b) is the point of the line {c·a} **closest** to b: minimise
f(c) = ‖b − c·a‖² by differentiation and compare with the formula.
