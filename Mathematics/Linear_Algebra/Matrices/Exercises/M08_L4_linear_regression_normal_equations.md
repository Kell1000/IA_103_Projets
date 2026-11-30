# M08 — Linear Regression With Matrices (HR Dataset)

[← Matrices](../README.md) · [Solution](../Solutions/M08_L4_linear_regression_normal_equations.py)

## Category
Matrices (application to machine learning)

## Difficulty
Advanced — **Level 4** (real data)

## Objective
Derive and implement least-squares regression as a **matrix problem**, β = (XᵀX)⁻¹Xᵀy, and
see how rank and conditioning affect it.

## Dataset
[`Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv`](../../../../Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv)
(IBM HR Analytics, 1 470 employees) — the same data as the M104 *HR attrition* project.

## Problem Statement
Goal: predict `MonthlyIncome`.

1. Build the design matrix X with a column of ones and the feature `TotalWorkingYears`.
   What is its shape? Why the column of ones?
2. Compute β by solving the **normal equations** XᵀXβ = Xᵀy with `np.linalg.solve`
   (not `inv`). Interpret β₀ and β₁ in dollars.
3. Write `r_squared(y, y_hat)`. Compute R².
4. Add `JobLevel`. How does R² change? Interpret the new coefficient of `TotalWorkingYears`:
   why did it drop so much?
5. Add `YearsAtCompany` and `Age`. R² barely moves — compute the condition number of XᵀX
   (`np.linalg.cond`) for the three models. What does it tell you?
6. Add a column `TotalWorkingMonths = 12 · TotalWorkingYears`. What happens to XᵀX and to
   `np.linalg.solve`? Which tool still works and what does it return?

## Example
```
Input:  X = [[1, 0], [1, 1], [1, 2]],  y = [1, 3, 5]
Output: β = [1, 2]       (y = 1 + 2x exactly), R² = 1
```

## Hints
<details><summary>Hint 1</summary>Minimising ‖y − Xβ‖² means y − Xβ must be orthogonal to every column of X (V05!): Xᵀ(y − Xβ) = 0.</details>
<details><summary>Hint 2</summary>R² = 1 − SS_res / SS_tot with SS_tot = Σ(yᵢ − ȳ)².</details>
<details><summary>Hint 3</summary>JobLevel and TotalWorkingYears are correlated: part of the "experience effect" was in fact a "level effect".</details>

## Mathematical Reasoning (think first)
When is XᵀX invertible? Relate it to the rank of X (V06, M06).

## Solution
[`../Solutions/M08_L4_linear_regression_normal_equations.py`](../Solutions/M08_L4_linear_regression_normal_equations.py)

## Complexity Analysis
Forming XᵀX for n samples and p features, then solving?

## Edge Cases
- perfectly collinear columns, more features than samples, a constant feature (duplicate of
  the intercept).

## Challenge
Implement **ridge regression** β = (XᵀX + λI)⁻¹Xᵀy and show it fixes question 6. Relate λ to
the L2 regularisation of the M108 notebook
[`Regularisation_FR (1).ipynb`](../../../../Projets_M108/Regularisation_FR%20%281%29.ipynb).
