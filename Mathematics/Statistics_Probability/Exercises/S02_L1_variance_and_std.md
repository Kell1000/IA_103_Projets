# S02 — Range, Variance and Standard Deviation

[← Statistics](../README.md) · [Solution](../Solutions/S02_L1_variance_and_std.py)

## Category
Statistics — Descriptive

## Difficulty
Beginner — **Level 1**

## Objective
Measure spread, understand population vs sample variance (n vs n − 1), and compute variance
in a numerically stable way.

## Problem Statement
1. Implement `data_range(xs)`, `variance(xs, sample=True)` and `std(xs, sample=True)`.
2. Two bus lines have the same mean waiting time (10 min):
   `A = [9, 10, 11, 10, 10, 9, 11]`, `B = [2, 18, 10, 1, 19, 10, 10]`.
   Which line would you take to arrive on time for an exam? Justify with numbers.
3. **Simulation.** Draw 10 000 samples of size 5 from a population with known variance
   (e.g. a die: σ² = 35/12). Average the variance estimates with n and with n − 1. Which one
   is unbiased?
4. **Numerical trap.** Compute the variance of `[1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]` with
   the "shortcut" formula E[X²] − E[X]². Compare with the true value 22.5. Then implement
   **Welford's** one-pass algorithm.

## Example
```
Input:  variance([2, 4, 4, 4, 5, 5, 7, 9], sample=False)  →  4.0
Input:  std([2, 4, 4, 4, 5, 5, 7, 9], sample=False)       →  2.0
```

## Hints
<details><summary>Hint 1</summary>Variance = average squared distance to the mean. The unit is the square of the data unit.</details>
<details><summary>Hint 2</summary>In the shortcut formula you subtract two numbers ≈ 1e18. A double has ~16 significant digits.</details>
<details><summary>Hint 3</summary>Welford: update the mean and the sum of squared deviations M₂ with each new value: δ = x − mean; mean += δ/k; M₂ += δ·(x − mean).</details>

## Mathematical Reasoning (think first)
Why does Σ(xᵢ − x̄)² tend to be *smaller* than Σ(xᵢ − μ)²? (Hint: S01's minimisation property.)

## Solution
[`../Solutions/S02_L1_variance_and_std.py`](../Solutions/S02_L1_variance_and_std.py)

## Complexity Analysis
Two-pass vs one-pass algorithms: time and memory?

## Edge Cases
- a single value (sample variance undefined), constant data, huge offsets.

## Challenge
Make Welford's algorithm **mergeable**: combine the statistics of two chunks of data without
re-reading them (useful for data that does not fit in memory, e.g. the 93 MB NYC taxi CSV).
