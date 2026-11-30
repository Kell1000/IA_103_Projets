# S04 — Probability, Conditioning and Simulation

[← Statistics](../README.md) · [Solution](../Solutions/S04_L2_probability_and_conditioning.py)

## Category
Probability

## Difficulty
Intermediate — **Level 2**

## Objective
Compute probabilities exactly by counting, check them by Monte-Carlo simulation, and reason
correctly with conditional probability and independence.

## Problem Statement
1. **Two dice.** Compute exactly (enumerate the 36 outcomes) and by simulation (100 000 throws,
   fixed seed):
   - a) P(sum = 7) b) P(sum = 7 | first die = 3) c) P(first die = 3 | sum = 7)
   - d) Are the events "sum = 7" and "first die = 3" independent? And "sum = 8" and
     "first die = 3"?
2. **Birthday problem.** Write `p_shared_birthday(n)` (exact formula) and find the smallest n
   with probability > 50 %. Check one value by simulation.
3. **HR data, conditional proportions.** From the contingency table of the M104 HR project:

   | Department | Attrition = No | Attrition = Yes |
   |---|---|---|
   | Human Resources | 51 | 12 |
   | R&D | 828 | 133 |
   | Sales | 354 | 92 |

   Compute P(Yes), P(Yes | Sales), P(Sales | Yes). Why are the last two different? Which one
   answers "is Sales a risky department"?

## Example
```
Input:  exact P(sum = 7)   →  1/6 ≈ 0.1667
```

## Hints
<details><summary>Hint 1</summary><code>itertools.product(range(1, 7), repeat=2)</code> enumerates all outcomes. Use <code>fractions.Fraction</code> for exact answers.</details>
<details><summary>Hint 2</summary>Birthday: compute the complement, P(all different) = (365/365)·(364/365)·…</details>
<details><summary>Hint 3</summary>P(A | B) divides by the size of B: different denominators.</details>

## Mathematical Reasoning (think first)
How large must the number of simulations be so that the simulation error on a probability
p ≈ 0.17 is below 0.005? (The standard error of a proportion is √(p(1−p)/N).)

## Solution
[`../Solutions/S04_L2_probability_and_conditioning.py`](../Solutions/S04_L2_probability_and_conditioning.py)

## Complexity Analysis
Enumeration of k dice? Simulation with N trials?

## Edge Cases
- conditioning on an event of probability 0, n > 365 in the birthday problem.

## Challenge
**Monty Hall.** Simulate the game (3 doors, the host opens an empty door you did not choose)
and estimate the win probability when you switch vs when you stay. Then explain the result
with conditional probability.
