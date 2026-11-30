# S11 — Full Pipeline: Do Diabetic Patients Have Higher Glucose?

[← Statistics](../README.md) · [Solution](../Solutions/S11_L4_diabetes_glucose_t_test.py)

## Category
Statistics — Inferential (real data)

## Difficulty
Advanced — **Level 4** (real-world application)

## Objective
Run the **M104 standard pipeline** (business question → hypotheses → cleaning → EDA → test →
interpretation) on real data, with code you understand line by line — and catch a data
problem that silently changes the result.

## Dataset
[`Projets_M104/hafsa_khadija/Healthcare-Diabetes.csv`](../../../Projets_M104/hafsa_khadija/Healthcare-Diabetes.csv)
— M104 project 2. Compare your results with the team's notebook
[`Diabète_analyse.ipynb`](../../../Projets_M104/hafsa_khadija/Diabète_analyse.ipynb).

## Problem Statement
1. **Hypotheses.** Write H₀ and H₁ for "is the mean glucose different between diabetic
   (`Outcome = 1`) and non-diabetic patients?".
2. **Data quality.**
   - Count impossible zeros in `Glucose`. Remove those rows for this analysis (why not
     replace them by the median here?).
   - Count duplicated rows **ignoring the `Id` column**. What do you find? Explain why
     duplicates matter for a t-test even though they barely change the means.
3. **EDA.** Mean, median, std and n of glucose per group (after cleaning). Use
   `S03.five_number_summary` for each group.
4. **Test.** Welch's t-test (S08) — before and after removing duplicates. Compare t, p and
   the confidence interval of the difference.
5. **Effect size.** Cohen's d and the 95 % CI of the mean difference (mg/dL).
6. **Conclusion** in 3 sentences for a doctor (no jargon), including the size of the
   difference.

## Example
```
Expected order of magnitude: diabetic mean ≈ 140 mg/dL, non-diabetic ≈ 110 mg/dL.
```

## Hints
<details><summary>Hint 1</summary><code>df.drop(columns="Id").duplicated().sum()</code></details>
<details><summary>Hint 2</summary>The t statistic grows like √n: copying every row 3 times multiplies t by ≈ √3 without adding information.</details>
<details><summary>Hint 3</summary>CI of the difference: (x̄₁ − x̄₂) ± t_crit · √(s₁²/n₁ + s₂²/n₂).</details>

## Mathematical Reasoning (think first)
The t-test assumes independent observations. Which assumption do duplicated rows violate,
and in which direction does it bias the p-value?

## Solution
[`../Solutions/S11_L4_diabetes_glucose_t_test.py`](../Solutions/S11_L4_diabetes_glucose_t_test.py)

## Complexity Analysis
Whole pipeline for n rows?

## Edge Cases
- missing values encoded as 0, duplicates, very unequal group sizes and variances.

## Challenge
Repeat the analysis for `BMI` and `Age`. Correct for multiple testing (Bonferroni) and rank
the three variables by effect size.
