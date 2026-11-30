# S06 — Random Variables and Probability Distributions

[← Statistics](../README.md) · [Solution](../Solutions/S06_L3_random_variables_distributions.py)

## Category
Probability — Distributions

## Difficulty
Advanced — **Level 3**

## Objective
Implement the binomial, Poisson and normal distributions, compute expectations and variances
from their definitions, and pick the right model for a real question.

## Problem Statement
1. Implement `binomial_pmf(k, n, p)`, `poisson_pmf(k, lam)` and `normal_pdf(x, mu, sigma)`
   from the formulas (use `math.comb`, `math.exp`, `math.factorial` or `math.lgamma`).
2. Write `expectation(pmf_values)` and `variance(pmf_values)` for a discrete distribution
   given as `{value: probability}`. Check numerically that Binomial(10, 0.3) has mean np and
   variance np(1 − p), and that its probabilities sum to 1.
3. **A/B testing (M104 project 1).** A landing page converts 2.5 % of visitors. Out of 400
   visitors, what is P(at least 15 conversions)? Compute it exactly (binomial), then with the
   Poisson approximation, then with the normal approximation (with continuity correction).
   Which approximation is better here and why?
4. **Call centre.** On average 4 calls arrive per minute. P(no call in a minute)? P(more than
   8)? Which distribution and which assumption?
5. **Heights.** Adult heights ~ Normal(170, 8²) cm. What fraction is above 186 cm? Between
   162 and 178? Relate to the 68-95-99.7 rule.

## Example
```
Input:  binomial_pmf(2, 4, 0.5)   →  0.375
Input:  poisson_pmf(0, 4)         →  0.0183
```

## Hints
<details><summary>Hint 1</summary>For large n, compute the binomial in log-space to avoid overflow: <code>lgamma</code>.</details>
<details><summary>Hint 2</summary>Poisson(λ = np) approximates Binomial(n, p) when n is large and p small.</details>
<details><summary>Hint 3</summary>P(X ≥ 15) ≈ P(Z ≥ (14.5 − np)/√(np(1−p))) with the continuity correction. Use <code>special_functions.normal_cdf</code>.</details>

## Mathematical Reasoning (think first)
Derive E[X] = np for the binomial by writing X as a sum of n Bernoulli variables. Why is this
much easier than summing k·C(n,k)pᵏ(1−p)ⁿ⁻ᵏ?

## Solution
[`../Solutions/S06_L3_random_variables_distributions.py`](../Solutions/S06_L3_random_variables_distributions.py)

## Complexity Analysis
Computing a full binomial table for n trials?

## Edge Cases
- p = 0 or 1, k > n, k < 0, very large n (overflow), σ ≤ 0.

## Challenge
Simulate 100 000 Binomial(400, 0.025) draws with NumPy and compare the empirical histogram to
the exact pmf and to both approximations.
