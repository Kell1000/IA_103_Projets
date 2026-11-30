# S09 — Covariance, Pearson and Spearman Correlation

[← Statistics](../README.md) · [Solution](../Solutions/S09_L3_covariance_correlation.py)

## Category
Statistics — Correlation

## Difficulty
Advanced — **Level 3**

## Objective
Implement covariance and two correlation coefficients, and learn the situations where a
correlation coefficient lies.

## Problem Statement
1. Implement `covariance(x, y)` (sample), `pearson(x, y)`, `rank(values)` (average ranks for
   ties) and `spearman(x, y)`.
2. Show that `pearson(x, y)` is the cosine of the angle between the **centred** vectors
   x − x̄ and y − ȳ (link with [V04](../../Linear_Algebra/Vectors/Exercises/V04_L2_unit_vectors_and_angles.md)).
3. **Traps.** Compute Pearson and Spearman for:
   - a) `x = [1..10]`, `y = eˣ` (monotonic but not linear)
   - b) `x = [-5..5]`, `y = x²` (perfect dependence, zero correlation!)
   - c) `x = [1..10]`, `y = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]` plus one extra point (30, −20)
   Explain each result.
4. Changing the unit of x (cm → m) changes the covariance but not the correlation. Prove it.
5. The HR dataset shows a strong correlation between `TotalWorkingYears` and `MonthlyIncome`.
   Give two reasons why that does **not** prove that experience *causes* a higher income.

## Example
```
Input:  rank([10, 20, 20, 30])  →  [1.0, 2.5, 2.5, 4.0]
Input:  pearson([1, 2, 3], [2, 4, 6])  →  1.0
```

## Hints
<details><summary>Hint 1</summary>r = Σ(xᵢ−x̄)(yᵢ−ȳ) / √(Σ(xᵢ−x̄)² · Σ(yᵢ−ȳ)²).</details>
<details><summary>Hint 2</summary>Spearman = Pearson applied to the ranks.</details>
<details><summary>Hint 3</summary>cov(ax + b, y) = a·cov(x, y), and std(ax + b) = |a|·std(x).</details>

## Mathematical Reasoning (think first)
Why is |r| ≤ 1? (Cauchy–Schwarz, V02.) When is |r| = 1 exactly?

## Solution
[`../Solutions/S09_L3_covariance_correlation.py`](../Solutions/S09_L3_covariance_correlation.py)

## Complexity Analysis
Pearson O(?), Spearman O(?) (sorting).

## Edge Cases
- constant variable (std = 0 → r undefined), ties, n = 2 (r is always ±1).

## Challenge
Compute the full correlation **matrix** of the numeric HR columns with one matrix product
(standardise, then Zᵀ Z / (n − 1)) and list the 5 most correlated pairs.
