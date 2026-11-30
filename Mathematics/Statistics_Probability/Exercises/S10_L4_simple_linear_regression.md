# S10 — Simple Linear Regression on the HR Dataset

[← Statistics](../README.md) · [Solution](../Solutions/S10_L4_simple_linear_regression.py)

## Category
Statistics — Regression

## Difficulty
Advanced — **Level 4** (real data)

## Objective
Fit a regression line from covariance and variance, quantify its uncertainty, and check its
assumptions with residuals.

## Dataset
[`Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv`](../../../Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv)

## Problem Statement
Model: `MonthlyIncome = a + b · TotalWorkingYears + error`.

1. Compute b = cov(x, y)/var(x) and a = ȳ − b·x̄ using **your S09 functions**. Interpret b.
2. Compute R² two ways: 1 − SS_res/SS_tot and r². Are they equal? Why?
3. Standard error of the slope: SE(b) = √(SS_res/(n − 2)) / √(Σ(xᵢ − x̄)²). Build a 95 % CI for
   b and test H₀: b = 0.
4. Predict the income of an employee with 10 years of experience. Then predict for **45 years**
   (max in data: 40). What is wrong with the second prediction?
5. **Residual analysis.** Compute the residuals and compare their spread for employees with
   < 5 years vs > 20 years of experience. Which assumption of linear regression is violated?
   Suggest a fix (hint: model log(income)).
6. Check that your a and b are identical to the M08 matrix solution.

## Example
```
Input:  x = [1, 2, 3, 4], y = [3, 5, 7, 9]
Output: a = 1, b = 2, R² = 1
```

## Hints
<details><summary>Hint 1</summary>The line always passes through (x̄, ȳ).</details>
<details><summary>Hint 2</summary>For large n, the t quantile with n − 2 df is ≈ 1.96.</details>
<details><summary>Hint 3</summary>Compare <code>residuals[x &lt; 5].std()</code> and <code>residuals[x &gt; 20].std()</code>.</details>

## Mathematical Reasoning (think first)
Derive a and b by setting the partial derivatives of Σ(yᵢ − a − b xᵢ)² to zero.

## Solution
[`../Solutions/S10_L4_simple_linear_regression.py`](../Solutions/S10_L4_simple_linear_regression.py)

## Complexity Analysis
Fitting the line for n points?

## Edge Cases
- all x equal (var = 0), extrapolation, influential points, heteroscedasticity.

## Challenge
Fit `log(MonthlyIncome)` instead. Interpret the new slope as a **percentage** increase per
year and compare the residual spreads again.
