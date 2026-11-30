# Statistics & Probability

[← Mathematics](../README.md) · [Home](../../README.md)

**Start here:** read the lesson → [CONCEPTS.md](CONCEPTS.md), then solve the exercises in order.
The M104 lecture decks are in [`Projets_M104/`](../../Projets_M104/README.md).

Solutions are in [`Solutions/`](Solutions/) and run with
`python Mathematics/Statistics_Probability/Solutions/<file>.py`. They only need NumPy and
Pandas: p-values are computed by [`special_functions.py`](Solutions/special_functions.py)
(a utility, not an exercise). If SciPy is installed, the checks also compare with it.

## Exercises

| ID | Level | Exercise | Concepts | Solution |
|---|---|---|---|---|
| S01 | 1 | [Mean, median, mode](Exercises/S01_L1_central_tendency.md) | central tendency, skewness, quickselect | [py](Solutions/S01_L1_central_tendency.py) |
| S02 | 1 | [Range, variance, standard deviation](Exercises/S02_L1_variance_and_std.md) | n vs n − 1, Welford's algorithm | [py](Solutions/S02_L1_variance_and_std.py) |
| S03 | 2 | [Quartiles, percentiles, outliers](Exercises/S03_L2_quartiles_percentiles_outliers.md) | interpolation, IQR, Tukey fences, masking | [py](Solutions/S03_L2_quartiles_percentiles_outliers.py) |
| S04 | 2 | [Probability and conditioning](Exercises/S04_L2_probability_and_conditioning.md) | counting, conditional probability, independence, simulation | [py](Solutions/S04_L2_probability_and_conditioning.py) |
| S05 | 2 | [Bayes' theorem](Exercises/S05_L2_bayes_theorem.md) | base-rate fallacy, odds, precision/recall | [py](Solutions/S05_L2_bayes_theorem.py) |
| S06 | 3 | [Random variables and distributions](Exercises/S06_L3_random_variables_distributions.md) | binomial, Poisson, normal, E[X], Var(X) | [py](Solutions/S06_L3_random_variables_distributions.py) |
| S07 | 3 | [Sampling, CLT, confidence intervals](Exercises/S07_L3_sampling_clt_confidence_intervals.md) | standard error, coverage, t vs z, bootstrap | [py](Solutions/S07_L3_sampling_clt_confidence_intervals.py) |
| S08 | 3 | [Hypothesis testing](Exercises/S08_L3_hypothesis_testing.md) | Welch t-test, permutation test, effect size, type I error | [py](Solutions/S08_L3_hypothesis_testing.py) |
| S09 | 3 | [Covariance and correlation](Exercises/S09_L3_covariance_correlation.md) | Pearson, Spearman, traps, causation | [py](Solutions/S09_L3_covariance_correlation.py) |
| S10 | 4 | [Simple linear regression](Exercises/S10_L4_simple_linear_regression.md) | least squares, SE of slope, residuals — *HR dataset* | [py](Solutions/S10_L4_simple_linear_regression.py) |
| S11 | 4 | [Glucose t-test pipeline](Exercises/S11_L4_diabetes_glucose_t_test.md) | M104 pipeline, data quality, duplicates — *Diabetes dataset* | [py](Solutions/S11_L4_diabetes_glucose_t_test.py) |
| S12 | 4 | [χ² test of independence](Exercises/S12_L4_chi_square_hr_attrition.md) | contingency tables, residuals, Cramér's V — *HR dataset* | [py](Solutions/S12_L4_chi_square_hr_attrition.py) |

**Levels:** 1 = direct application · 2 = multi-step · 3 = combining concepts · 4 = real-world data science.

← [Matrices](../Linear_Algebra/Matrices/README.md) · Related: [M104 projects](../../Projets_M104/README.md)
