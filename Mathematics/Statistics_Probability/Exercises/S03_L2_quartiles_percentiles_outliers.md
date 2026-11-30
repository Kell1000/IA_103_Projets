# S03 — Quartiles, Percentiles and Outliers

[← Statistics](../README.md) · [Solution](../Solutions/S03_L2_quartiles_percentiles_outliers.py)

## Category
Statistics — Descriptive

## Difficulty
Intermediate — **Level 2**

## Objective
Compute percentiles by interpolation, build the five-number summary behind a boxplot, and
detect outliers with Tukey's fences — the method used in the M104 *E-commerce* project.

## Problem Statement
1. Implement `percentile(xs, p)` (p in [0, 100]) with **linear interpolation** at rank
   h = (n − 1)·p/100 in the sorted data. It must match `np.percentile` (default method).
2. `five_number_summary(xs)` → (min, Q1, median, Q3, max).
3. `tukey_outliers(xs, k=1.5)` → values outside [Q1 − k·IQR, Q3 + k·IQR].
4. Taxi trips (minutes): `[7, 9, 10, 11, 12, 12, 13, 14, 15, 16, 18, 21, 95]`.
   - Find the outliers. Is 95 min an error or a real trip? What would you check?
   - Compare the "3-sigma rule" (outlier if |x − mean| > 3·std) with Tukey's fences.
   - Add two more long trips, 90 and 92 min, and compare again. Which method is fooled by
     the outliers themselves?
5. Why does `np.percentile(xs, 25)` sometimes differ from what you computed by hand at school
   ("median of the lower half")? Show both on `[1, 2, 3, 4, 5, 6]`.

## Example
```
Input:  percentile([1, 2, 3, 4], 25)
Output: 1.75
```

## Hints
<details><summary>Hint 1</summary>h = (n−1)·p/100; take the elements at ⌊h⌋ and ⌈h⌉ and interpolate with weight h − ⌊h⌋.</details>
<details><summary>Hint 2</summary>The outlier inflates the std, which widens the "mean ± 2·std" interval — it can hide itself.</details>

## Mathematical Reasoning (think first)
Why are quartiles robust while mean and std are not? What fraction of the data must be
corrupted before Q1 changes arbitrarily?

## Solution
[`../Solutions/S03_L2_quartiles_percentiles_outliers.py`](../Solutions/S03_L2_quartiles_percentiles_outliers.py)

## Complexity Analysis
Percentile with sorting? Several percentiles of the same data?

## Edge Cases
- p = 0 and p = 100, a single value, many tied values (IQR = 0 → everything else is an
  outlier!).

## Challenge
Apply `tukey_outliers` to the `Quantity` column of
`Projets_M104/ayoub_yassine/online_retail.csv` (45 MB — read it with `usecols`). What
proportion is flagged? Are negative quantities (returns) outliers or a different population?
