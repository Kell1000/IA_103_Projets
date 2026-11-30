# P04 — Balanced Brackets and Expression Evaluation

[← Python](../../README.md) · [Solution](../Solutions/P04_L2_stack_brackets.py)

## Category
Python / Algorithms (data structures)

## Difficulty
Intermediate — **Level 2**

## Objective
Recognise problems with a "last opened, first closed" structure and solve them with a stack.

## Problem Statement
1. `is_balanced(s)`: `True` if every `(`, `[`, `{` is closed in the right order.
   Other characters are ignored.
2. `first_error(s)`: the index of the first problematic character (or `None`) — useful to
   show an error message to a user.
3. `evaluate_rpn(tokens)`: evaluate an expression in Reverse Polish Notation, e.g.
   `["3", "4", "+", "2", "*"]` → 14.
4. `to_rpn(expr)`: convert an infix expression with `+ − * /` and parentheses
   (e.g. `"(3 + 4) * 2"`) to RPN with the **shunting-yard** algorithm, respecting operator
   precedence and left associativity. Then evaluate `"3 + 4 * 2 / (1 - 5)"`.

## Example
```
Input:  is_balanced("np.array([[1, 2], [3, 4]])")  →  True
Input:  is_balanced("([)]")                        →  False
```

## Hints
<details><summary>Hint 1</summary>Push opening brackets; on a closing bracket, the top of the stack must be its partner.</details>
<details><summary>Hint 2</summary>At the end, the stack must be empty.</details>
<details><summary>Hint 3</summary>RPN: push numbers; an operator pops two operands (careful with the order for − and /).</details>

## Mathematical Reasoning (think first)
Why is a simple counter (+1 for `(`, −1 for `)`) enough for one bracket type but not for
three?

## Solution
[`../Solutions/P04_L2_stack_brackets.py`](../Solutions/P04_L2_stack_brackets.py)

## Complexity Analysis
Time and space for a string of length n?

## Edge Cases
- empty string, only closing brackets, unclosed brackets at the end, division by zero,
  negative results, malformed RPN (too few operands).

## Challenge
Add the power operator `^`, which is **right**-associative: 2 ^ 3 ^ 2 = 2⁹ = 512.
