# P05 — Counting Grid Paths: Recursion → Memoisation → Dynamic Programming

[← Python](../../README.md) · [Solution](../Solutions/P05_L3_grid_paths_dp.py)

## Category
Python / Algorithms (dynamic programming) + combinatorics

## Difficulty
Advanced — **Level 3**

## Objective
Transform an exponential recursive solution into a polynomial one, and check it against a
closed-form combinatorial formula.

## Problem Statement
A delivery robot starts at the top-left cell of an `m × n` grid and must reach the
bottom-right cell, moving only **right** or **down**.

1. `paths_recursive(m, n)`: count the paths with plain recursion. Time it for 12 × 12.
2. `paths_memo(m, n)`: same recursion with `functools.lru_cache`.
3. `paths_dp(grid)`: bottom-up table, where `grid` is a list of strings with `#` for blocked
   cells (`.` for free ones).
4. Prove that without obstacles the answer is C(m + n − 2, m − 1) and check it with
   `math.comb`.
5. **Probability link.** If the robot chooses right/down uniformly at random at each step
   (when both are possible), is every path equally likely? Estimate by simulation the
   probability of passing through the centre cell of a 5 × 5 grid and compare with
   (number of paths through the centre) / (total paths).

## Example
```
Input:  paths_dp(["...", ".#.", "..."])
Output: 2
```

## Hints
<details><summary>Hint 1</summary>paths(i, j) = paths(i − 1, j) + paths(i, j − 1): the last move came from above or from the left.</details>
<details><summary>Hint 2</summary>Every path is a word of (m − 1) "D" and (n − 1) "R" letters.</details>
<details><summary>Hint 3</summary>Near the border only one move is possible: paths through the border are <em>more</em> likely than others.</details>

## Mathematical Reasoning (think first)
How many times does the naive recursion compute paths(1, 1) for a 12 × 12 grid? Why does
caching make the total work O(m·n)?

## Solution
[`../Solutions/P05_L3_grid_paths_dp.py`](../Solutions/P05_L3_grid_paths_dp.py)

## Complexity Analysis
Recursive, memoised and DP versions — time and space? Can the DP use O(n) memory?

## Edge Cases
- start or end blocked, 1 × 1 grid, a wall that disconnects the grid, a single row.

## Challenge
Each cell now has a cost (e.g. traffic minutes). Find the path of **minimum total cost**
(same DP structure with `min` instead of `+`) and reconstruct the path itself.
