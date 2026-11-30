# Python & Problem Solving

[← Home](../README.md)

Algorithmic problems chosen because they teach a **reusable technique** and connect to data
science. Each problem asks for a brute-force idea first, then a better one, with complexity.

## A 5-step method for every problem

1. **Understand** — restate the problem; identify input, output, constraints.
2. **Examples** — work 2–3 small cases by hand, including an edge case.
3. **Brute force** — the simplest correct solution, even if slow. State its complexity.
4. **Improve** — which work is repeated? Can a data structure (dict, set, stack) or an
   invariant (sorted order, window) remove it?
5. **Test** — edge cases first (empty, one element, duplicates, negative numbers, huge input).

## Exercises

| ID | Level | Exercise | Technique | Solution |
|---|---|---|---|---|
| P01 | 1 | [Two sum](Problem_Solving/Exercises/P01_L1_two_sum.md) | hash map, O(n²) → O(n) | [py](Problem_Solving/Solutions/P01_L1_two_sum.py) |
| P02 | 2 | [Binary search and its invariants](Problem_Solving/Exercises/P02_L2_binary_search.md) | invariants, bisection, √x | [py](Problem_Solving/Solutions/P02_L2_binary_search.py) |
| P03 | 2 | [Sliding window — moving averages](Problem_Solving/Exercises/P03_L2_sliding_window.md) | window sums, deque, time series | [py](Problem_Solving/Solutions/P03_L2_sliding_window.py) |
| P04 | 2 | [Balanced brackets and expression evaluation](Problem_Solving/Exercises/P04_L2_stack_brackets.md) | stack | [py](Problem_Solving/Solutions/P04_L2_stack_brackets.py) |
| P05 | 3 | [Counting grid paths](Problem_Solving/Exercises/P05_L3_grid_paths_dp.md) | recursion → memoisation → DP, combinatorics | [py](Problem_Solving/Solutions/P05_L3_grid_paths_dp.py) |
| P06 | 3 | [A `Vector` class with operator overloading](Problem_Solving/Exercises/P06_L3_vector_class_oop.md) | OOP, dunder methods, immutability | [py](Problem_Solving/Solutions/P06_L3_vector_class_oop.py) |

Run a solution: `python Python/Problem_Solving/Solutions/P01_L1_two_sum.py`.

**Levels:** 1 = direct application · 2 = multi-step · 3 = combining concepts · 4 = real-world.
The Level 4 applications of Python are the data projects in
[`Projets_M104/`](../Projets_M104/README.md) and the L4 exercises of
[Mathematics](../Mathematics/README.md).
