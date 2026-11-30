# S07 — Sampling, the Central Limit Theorem and Confidence Intervals

[← Statistics](../README.md) · [Solution](../Solutions/S07_L3_sampling_clt_confidence_intervals.py)

## Category
Statistics — Inferential

## Difficulty
Advanced — **Level 3**

## Objective
*See* the Central Limit Theorem by simulation, build confidence intervals, and understand
what "95 % confidence" really means.

## Problem Statement
Population: taxi trip durations modelled as an **exponential** distribution with mean 12 min
(very right-skewed — like the NYC taxi data of M104 project 7).

1. Draw 5 000 samples of size n ∈ {2, 10, 50} with NumPy (`default_rng(seed)`), compute each
   sample mean. For each n, report the mean and std of the 5 000 sample means and compare with
   μ and σ/√n. Measure the skewness of the sample means: what happens as n grows?
2. Write `mean_ci(xs, confidence=0.95)` using x̄ ± z·s/√n (`special_functions.normal_ppf`).
3. **Coverage experiment.** Repeat 2 000 times: draw a sample of size n, build the 95 % CI,
   check whether it contains the true mean 12. What proportion does, for n = 5 and n = 100?
   Explain the gap for small n, and fix it with the Student t quantile.
4. How many trips must be sampled to estimate the mean duration within ± 0.5 min with 95 %
   confidence?
5. Which sentence is correct? (a) "There is a 95 % probability that μ is in [10.8, 13.1]."
   (b) "95 % of intervals built this way contain μ."

## Example
```
Input:  mean_ci([10, 12, 14, 11, 13])
Output: (10.614, 13.386)   # 12 ± 1.96·1.581/√5
```

## Hints
<details><summary>Hint 1</summary>Skewness = mean of ((x − x̄)/s)³. Exponential has skewness 2; the CLT predicts 2/√n for the mean.</details>
<details><summary>Hint 2</summary>For small n, s underestimates σ often, and the z quantile is too small: the t quantile with n − 1 degrees of freedom is wider.</details>
<details><summary>Hint 3</summary>Margin = z·σ/√n ≤ 0.5 ⇒ n ≥ (z·σ/0.5)². For an exponential, σ = mean.</details>

## Mathematical Reasoning (think first)
Why is Var(x̄) = σ²/n? (Use Var(ΣXᵢ) = ΣVar(Xᵢ) for independent draws.)

## Solution
[`../Solutions/S07_L3_sampling_clt_confidence_intervals.py`](../Solutions/S07_L3_sampling_clt_confidence_intervals.py)

## Complexity Analysis
Vectorised simulation of R samples of size n: time and memory?

## Edge Cases
- n = 1 (no sample std), confidence 0 or 1, non-independent samples (time series!).

## Challenge
Build a **bootstrap** CI (resample the sample with replacement 5 000 times, take the 2.5 % and
97.5 % percentiles of the means) and compare its coverage with the t interval for n = 10.
