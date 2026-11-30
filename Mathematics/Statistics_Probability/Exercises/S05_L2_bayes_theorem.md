# S05 — Bayes' Theorem and the Base-Rate Fallacy

[← Statistics](../README.md) · [Solution](../Solutions/S05_L2_bayes_theorem.py)

## Category
Probability

## Difficulty
Intermediate — **Level 2**

## Objective
Invert conditional probabilities with Bayes' theorem and understand why rare events make
"accurate" tests misleading — the logic behind every classifier's precision.

## Problem Statement
1. Write `posterior(prior, sensitivity, specificity)` returning P(disease | positive test).
   - sensitivity = P(+ | disease), specificity = P(− | healthy).
2. A screening test for a disease has sensitivity 99 % and specificity 95 %. Prevalence in
   the population is 1 %.
   - What is P(disease | +)? Explain the result with a table of **10 000 people**
     (natural frequencies).
3. The patient takes a **second, independent** test, also positive. Update the probability
   (the previous posterior becomes the new prior).
4. In a diabetes clinic the prevalence is 35 % (close to the M104 dataset). Same test: what is
   P(disease | +) now? Conclude about using the same test in two populations.
5. **Spam filter.** 40 % of emails are spam. The word "free" appears in 25 % of spams and 2 %
   of normal emails. P(spam | "free")?

## Example
```
Input:  posterior(prior=0.5, sensitivity=0.9, specificity=0.9)
Output: 0.9
```

## Hints
<details><summary>Hint 1</summary>P(+) = P(+ | D)P(D) + P(+ | not D)P(not D), and P(+ | not D) = 1 − specificity.</details>
<details><summary>Hint 2</summary>Out of 10 000 people, how many are sick? How many of the healthy ones test positive?</details>

## Mathematical Reasoning (think first)
Show that P(D | +) / P(not D | +) = [P(+ | D) / P(+ | not D)] × [P(D) / P(not D)]: posterior
odds = likelihood ratio × prior odds. Why does this make sequential updating easy?

## Solution
[`../Solutions/S05_L2_bayes_theorem.py`](../Solutions/S05_L2_bayes_theorem.py)

## Complexity Analysis
O(1) — but think about k sequential tests.

## Edge Cases
- prior 0 or 1 (no amount of evidence changes it), specificity 1 (no false positives).

## Challenge
Link with machine learning: for a classifier, sensitivity = recall and P(D | +) = precision.
Compute precision and recall of a model from a confusion matrix, and show how precision
changes when the class balance changes while recall does not.
