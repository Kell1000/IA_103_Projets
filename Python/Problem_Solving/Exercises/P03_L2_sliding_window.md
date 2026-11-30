# P03 — Sliding Window: Moving Averages and Pollution Peaks

[← Python](../../README.md) · [Solution](../Solutions/P03_L2_sliding_window.py)

## Category
Python / Algorithms (time series)

## Difficulty
Intermediate — **Level 2**

## Objective
Avoid recomputing overlapping work: update a window in O(1) instead of re-summing it.

## Problem Statement
Hourly pollution measurements (like `Projets_M104/Ziyad_Abdennour/AirQuality.csv`).

1. `moving_average(xs, k)`: the list of averages of every window of `k` consecutive values.
   Write a naive O(n·k) version and an O(n) version.
2. `max_window_sum(xs, k)`: start index and value of the window with the largest sum — the
   "worst k hours" of pollution.
3. `sliding_max(xs, k)`: maximum of every window in O(n) total, using a `collections.deque`
   of indices.
4. `longest_streak_above(xs, threshold)`: length of the longest run of consecutive values
   strictly above a health threshold.

## Example
```
Input:  moving_average([1, 2, 3, 4, 5], 2)   →  [1.5, 2.5, 3.5, 4.5]
Input:  sliding_max([1, 3, -1, -3, 5, 3, 6, 7], 3)  →  [3, 3, 5, 5, 6, 7]
```

## Hints
<details><summary>Hint 1</summary>New window sum = old sum + entering value − leaving value.</details>
<details><summary>Hint 2</summary>For the sliding max, keep in the deque only indices whose values are decreasing: a smaller element before a bigger one can never be a maximum again.</details>

## Mathematical Reasoning (think first)
How many windows of size k exist in a list of n values? Why is the deque version O(n) even
though there is a `while` loop inside the `for` loop?

## Solution
[`../Solutions/P03_L2_sliding_window.py`](../Solutions/P03_L2_sliding_window.py)

## Complexity Analysis
Naive vs incremental moving average; sliding max (amortised analysis)?

## Edge Cases
- k > n, k = 1, k ≤ 0, missing values (the AirQuality file encodes them as −200!).

## Challenge
Compare your `moving_average` with `pandas.Series.rolling(k).mean()` on the `CO(GT)` column
of the AirQuality dataset (read it with `sep=";", decimal=","`) after replacing −200 by NaN.
How does pandas handle NaN in windows?
