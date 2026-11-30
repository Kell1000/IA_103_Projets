# P01 — Two Sum

[← Python](../../README.md) · [Solution](../Solutions/P01_L1_two_sum.py)

## Category
Python / Algorithms

## Difficulty
Beginner — **Level 1**

## Objective
Replace a nested loop by a dictionary lookup, and reason about time/space trade-offs.

## Problem Statement
Given a list of integers `nums` and an integer `target`, return the indices `(i, j)` with
`i < j` and `nums[i] + nums[j] == target`, or `None` if no pair exists.

1. Write `two_sum_brute(nums, target)` with two loops.
2. Write `two_sum(nums, target)` in **one pass** using a dictionary.
3. **Application.** A budget of 100 € and a list of product prices: find two different
   products whose prices sum exactly to the budget.
4. Variant: return **all** pairs of *values* (no duplicates) that sum to `target`.

## Example
```
Input:  nums = [2, 7, 11, 15], target = 9
Output: (0, 1)
```

## Hints
<details><summary>Hint 1</summary>For each x, the number you need is target − x. Have you already seen it?</details>
<details><summary>Hint 2</summary>Store value → index of the elements seen so far. Check <em>before</em> inserting the current one (why?).</details>

## Mathematical Reasoning (think first)
How many pairs (i, j) with i < j exist in a list of n elements?

## Solution
[`../Solutions/P01_L1_two_sum.py`](../Solutions/P01_L1_two_sum.py)

## Complexity Analysis
Brute force vs dictionary — time and space?

## Edge Cases
- no solution, duplicates (`[3, 3]`, target 6), negative numbers, using the same element
  twice (`[3]`, target 6 must return `None`).

## Challenge
Solve it in O(n log n) time and O(1) extra space on a **sorted** list with two pointers.
