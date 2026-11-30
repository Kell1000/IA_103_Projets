# S01 — Mean, Median, Mode: Which Centre Tells the Truth?

[← Statistics](../README.md) · [Solution](../Solutions/S01_L1_central_tendency.py)

## Category
Statistics — Descriptive

## Difficulty
Beginner — **Level 1**

## Objective
Implement the three measures of central tendency and choose the right one for skewed data.

## Problem Statement
1. Implement `mean(xs)`, `median(xs)` and `modes(xs)` (return **all** most frequent values,
   sorted) without `statistics` or NumPy.
2. A start-up has 9 employees with monthly salaries (k€):
   `[2.1, 2.3, 2.3, 2.5, 2.6, 2.8, 3.0, 3.2, 25.0]` (the last one is the founder).
   - Compute mean, median and mode(s).
   - A job ad says "average salary: 5 k€". Is it a lie? Which measure should be published?
3. The founder's salary doubles. Which measures change?
4. Give a dataset where mean = median = mode, and one where they are all different.

## Example
```
Input:  median([3, 1, 2, 4])   →  2.5
Input:  modes([1, 2, 2, 3, 3]) →  [2, 3]
```

## Hints
<details><summary>Hint 1</summary>Sort first. If n is even, the median is the mean of the two middle values.</details>
<details><summary>Hint 2</summary>Count with a dictionary (or <code>collections.Counter</code>), then keep every value whose count equals the maximum.</details>

## Mathematical Reasoning (think first)
Prove that the mean minimises Σ(xᵢ − c)² and the median minimises Σ|xᵢ − c|. What does this
say about their sensitivity to one extreme value?

## Solution
[`../Solutions/S01_L1_central_tendency.py`](../Solutions/S01_L1_central_tendency.py)

## Complexity Analysis
Time of `mean`, `median` (with sorting), `modes`?

## Edge Cases
- empty list, a single value, all values distinct (every value is a mode?), even length.

## Challenge
Compute the median in **O(n) average time** without sorting (Quickselect).
