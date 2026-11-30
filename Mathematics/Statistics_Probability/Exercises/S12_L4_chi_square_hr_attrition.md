# S12 — χ² Test of Independence: Does Attrition Depend on the Department?

[← Statistics](../README.md) · [Solution](../Solutions/S12_L4_chi_square_hr_attrition.py)

## Category
Statistics — Inferential (real data)

## Difficulty
Advanced — **Level 4** (real-world application)

## Objective
Build the χ² test from its definition — contingency table, expected counts, statistic,
degrees of freedom, p-value — and interpret *where* the dependence comes from.

## Dataset
[`Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv`](../../../Projets_M104/hossam/WA_Fn-UseC_-HR-Employee-Attrition.csv)
— M104 project 6. Compare with the team's notebook
[`analyse_rh.ipynb`](../../../Projets_M104/hossam/analyse_rh.ipynb).

## Problem Statement
1. Build the contingency table `Department × Attrition` with `pd.crosstab`.
2. Write `expected_counts(table)`: Eᵢⱼ = (row total i × column total j) / N. Explain why this
   is the count expected **under independence** (use P(A ∩ B) = P(A)P(B)).
3. Write `chi_square(table)` → (χ², df, p-value) with χ² = Σ (O − E)² / E,
   df = (r − 1)(c − 1), p-value from `special_functions.chi2_sf`.
4. Conclude at α = 0.05. Then compute the **standardised residuals** (O − E)/√E: which cells
   contribute most? Translate into an HR recommendation.
5. Compute **Cramér's V** = √(χ² / (N·(min(r, c) − 1))). Is the association strong?
6. Repeat with `OverTime × Attrition`. Which factor is more strongly associated with leaving?

## Example
```
Input:  table [[10, 20], [20, 40]]
Output: χ² = 0, p = 1   (rows are proportional → perfect independence)
```

## Hints
<details><summary>Hint 1</summary>Expected counts in one line: <code>np.outer(row_totals, col_totals) / N</code>.</details>
<details><summary>Hint 2</summary>The χ² approximation needs expected counts ≥ 5 in every cell — check it.</details>
<details><summary>Hint 3</summary>|residual| > 2 is a cell where observed and expected clearly differ.</details>

## Mathematical Reasoning (think first)
Why are there only (r − 1)(c − 1) degrees of freedom once the margins are fixed?

## Solution
[`../Solutions/S12_L4_chi_square_hr_attrition.py`](../Solutions/S12_L4_chi_square_hr_attrition.py)

## Complexity Analysis
For a table with r rows and c columns built from N records?

## Edge Cases
- expected counts < 5 (use Fisher's exact test or merge categories), a row of zeros,
  2×2 tables (Yates' continuity correction in SciPy by default!).

## Challenge
Verify against `scipy.stats.chi2_contingency`. For the 2×2 OverTime table, explain why SciPy's
default result differs slightly from yours (`correction=True`).
