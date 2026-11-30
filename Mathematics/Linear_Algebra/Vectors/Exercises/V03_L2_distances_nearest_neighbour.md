# V03 — Distances and the Nearest Neighbour

[← Vectors](../README.md) · [Solution](../Solutions/V03_L2_distances_nearest_neighbour.py)

## Category
Vectors

## Difficulty
Intermediate — **Level 2** (multi-step)

## Objective
Use vector distances to make a decision, and discover that **the choice of distance and the
scale of the features change the answer**.

## Problem Statement
A clinic describes each patient by `(glucose mg/dL, BMI)`. Known patients:

| id | glucose | BMI | diabetic |
|---|---|---|---|
| A | 85  | 26.6 | no |
| B | 183 | 23.3 | yes |
| C | 89  | 28.1 | no |
| D | 137 | 43.1 | yes |
| E | 116 | 25.6 | no |

New patient: `x = (140, 25.0)`.

1. Write `euclidean(u, v)`, `manhattan(u, v)` and `cosine_similarity(u, v)`.
2. Write `nearest(x, points, distance)` returning the id of the closest known patient.
3. Find the nearest patient with Euclidean distance. Is it reasonable that 1 mg/dL of glucose
   counts exactly as much as 1 BMI point? Compare the spread of each feature.
4. **Standardise** each feature (z = (value − mean) / std, statistics computed on the 5 known
   patients) and redo question 3. Does the answer change?
5. Explain why cosine similarity is a poor choice here (hint: compare `(85, 26.6)` and
   `(170, 53.2)`).

## Example
```
Input:  euclidean([0, 0], [3, 4]), manhattan([0, 0], [3, 4])
Output: 5.0, 7
Input:  cosine_similarity([1, 0], [0, 2])
Output: 0.0
```

## Hints
<details><summary>Hint 1</summary>Distance = norm of the difference. Re-use what you did in V02.</details>
<details><summary>Hint 2</summary>Compute the standard deviation of each column: a gap of 18 BMI points is enormous, a gap of 18 mg/dL of glucose is not.</details>
<details><summary>Hint 3</summary>Cosine only looks at the <em>direction</em>: a vector and its double have similarity 1.</details>

## Mathematical Reasoning (think first)
When is d(u, v) = 0? Which axioms (symmetry, triangle inequality) does cosine *distance*
violate?

## Solution
[`../Solutions/V03_L2_distances_nearest_neighbour.py`](../Solutions/V03_L2_distances_nearest_neighbour.py)

## Complexity Analysis
`nearest` with m known points of dimension n?

## Edge Cases
- ties between two neighbours
- cosine with a zero vector (undefined)
- a feature with zero standard deviation during standardisation

## Challenge
Turn `nearest` into a **k-NN classifier** (majority vote of the k nearest). Evaluate it on
`Projets_M104/hafsa_khadija/Healthcare-Diabetes.csv` with a train/test split.
