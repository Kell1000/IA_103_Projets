# S08 — Hypothesis Testing: Welch's t-Test and the Permutation Test

[← Statistics](../README.md) · [Solution](../Solutions/S08_L3_hypothesis_testing.py)

## Category
Statistics — Inferential

## Difficulty
Advanced — **Level 3**

## Objective
Implement a two-sample test from scratch, understand what a p-value is by **building the null
distribution yourself**, and separate statistical from practical significance.

## Problem Statement
Two teaching methods (M104 project 3 asks the same question). Exam scores out of 20:

```
method_A = [12, 14, 11, 15, 13, 10, 14, 12, 16, 13, 11, 14]
method_B = [14, 16, 13, 17, 15, 18, 14, 16, 15, 17, 13, 16]
```

1. State H₀ and H₁ (two-sided).
2. Implement `welch_t(a, b)` returning the t statistic and the Welch–Satterthwaite degrees of
   freedom. Compute the p-value with `special_functions.t_sf`.
3. Implement `permutation_test(a, b, n_perm=10_000, seed=0)`: shuffle the pooled scores,
   split them into groups of the original sizes, and count how often |mean diff| is at least
   the observed one. Compare the two p-values.
4. Compute **Cohen's d**. Is the effect small, medium or large?
5. **Type I error by simulation.** Generate 2 000 pairs of samples from the *same* normal
   distribution and test each at α = 0.05. What fraction is rejected? What should it be?
6. **Big data trap.** Two groups of 200 000 values from Normal(100, 15) and Normal(100.2, 15).
   Is the difference significant? Is it important?

## Example
```
Input:  welch_t([1, 2, 3, 4], [2, 3, 4, 5])
Output: t ≈ -1.095, df = 6.0
```

## Hints
<details><summary>Hint 1</summary>t = (x̄₁ − x̄₂) / √(s₁²/n₁ + s₂²/n₂).</details>
<details><summary>Hint 2</summary>df = (v₁ + v₂)² / (v₁²/(n₁−1) + v₂²/(n₂−1)) with vᵢ = sᵢ²/nᵢ.</details>
<details><summary>Hint 3</summary>Two-sided p-value = 2·P(T > |t|). For the permutation test add 1 to numerator and denominator so that p is never exactly 0.</details>

## Mathematical Reasoning (think first)
Under H₀ the group labels are arbitrary. Why does that justify the permutation test? What
assumption does it make that the t-test does not, and vice versa?

## Solution
[`../Solutions/S08_L3_hypothesis_testing.py`](../Solutions/S08_L3_hypothesis_testing.py)

## Complexity Analysis
t-test vs permutation test with P permutations?

## Edge Cases
- zero variance in both groups, very small groups (n = 2), unequal sizes.

## Challenge
Implement the **two-proportion z-test** used in the A/B testing project
(`Projets_M104/imad_hamza/`) and test whether 2.55 % (ad, n = 564 577) vs 1.79 % (PSA,
n = 23 524) conversion is significant.
