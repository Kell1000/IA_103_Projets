# P02 — Binary Search and Its Invariants

[← Python](../../README.md) · [Solution](../Solutions/P02_L2_binary_search.py)

## Category
Python / Algorithms

## Difficulty
Intermediate — **Level 2**

## Objective
Write binary search **correctly** by reasoning with a loop invariant, then reuse the idea to
solve numerical problems (bisection).

## Problem Statement
1. `first_index_ge(a, x)`: in a sorted list `a`, return the first index `i` with
   `a[i] >= x` (or `len(a)` if none). Must be O(log n). Compare with `bisect.bisect_left`.
2. Use it to write `count_in_range(a, lo, hi)` = number of values in `[lo, hi]`.
3. `sqrt_bisect(y, eps)`: compute √y for y ≥ 0 by bisection to precision `eps`, without
   `math.sqrt` or `**`.
4. **Application.** Sorted exam scores of 10 000 students: how many scored between 12 and 15?
   What is the minimum score to be in the top 10 %?

## Example
```
Input:  first_index_ge([1, 3, 3, 5, 8], 3)  →  1
Input:  first_index_ge([1, 3, 3, 5, 8], 9)  →  5
Input:  sqrt_bisect(2, 1e-10)                →  1.4142135623…
```

## Hints
<details><summary>Hint 1</summary>Invariant: every index &lt; lo has a[i] &lt; x, every index ≥ hi has a[i] ≥ x. Start with lo = 0, hi = n.</details>
<details><summary>Hint 2</summary>Loop while lo &lt; hi; mid = (lo + hi) // 2; move lo or hi so the invariant stays true. When lo == hi, that is the answer.</details>
<details><summary>Hint 3</summary>For √y, search in [0, max(1, y)]: compare mid² with y.</details>

## Mathematical Reasoning (think first)
Why does the interval [lo, hi) strictly shrink at each step? How many steps for n = 10⁶?
For bisection, how many steps to reach precision ε on an interval of length L?

## Solution
[`../Solutions/P02_L2_binary_search.py`](../Solutions/P02_L2_binary_search.py)

## Complexity Analysis
Binary search and bisection?

## Edge Cases
- empty list, all elements < x, all ≥ x, duplicates, y = 0, 0 < y < 1 (√y > y!).

## Challenge
Use bisection to find the **interest rate** r such that a loan of 10 000 € repaid in 36
monthly instalments of 320 € satisfies 10 000 = Σₖ 320 / (1 + r)ᵏ.
