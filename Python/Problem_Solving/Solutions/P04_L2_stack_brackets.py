"""P04 — Balanced Brackets and Expression Evaluation (solution).

Reasoning
---------
A counter only checks that the numbers match; with several bracket types the
ORDER matters: "([)]" has balanced counts but closes '(' while '[' is open.
The most recently opened bracket must be closed first → stack (LIFO).

RPN: operands are pushed; an operator pops b (top) then a and pushes a op b
(order matters for - and /).

Shunting-yard: numbers go to the output; an operator first pops to the output
every operator on the stack with higher precedence (or equal precedence if
left-associative); '(' is pushed; ')' pops until '('.
"3 + 4 * 2 / (1 - 5)" → 3 4 2 * 1 5 - / + → 3 + 8 / -4 = 1.0.
'^' is right-associative: on equal precedence we do NOT pop.

Complexity
----------
O(n) time, O(n) space (the stack) for all functions.

Edge cases
----------
"" → balanced; ")" → error at 0; "((" → error at the first unclosed index;
malformed RPN → ValueError; division by zero → ZeroDivisionError.
"""

from __future__ import annotations

import operator
import re

PAIRS = {")": "(", "]": "[", "}": "{"}
OPS = {"+": (1, "L", operator.add), "-": (1, "L", operator.sub),
       "*": (2, "L", operator.mul), "/": (2, "L", operator.truediv),
       "^": (3, "R", operator.pow)}


def first_error(s: str) -> int | None:
    stack: list[int] = []
    for i, ch in enumerate(s):
        if ch in "([{":
            stack.append(i)
        elif ch in PAIRS:
            if not stack or s[stack[-1]] != PAIRS[ch]:
                return i
            stack.pop()
    return stack[0] if stack else None


def is_balanced(s: str) -> bool:
    return first_error(s) is None


def evaluate_rpn(tokens: list[str]) -> float:
    stack: list[float] = []
    for tok in tokens:
        if tok in OPS:
            if len(stack) < 2:
                raise ValueError(f"not enough operands for {tok!r}")
            b, a = stack.pop(), stack.pop()
            stack.append(OPS[tok][2](a, b))
        else:
            stack.append(float(tok))
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack[0]


def to_rpn(expr: str) -> list[str]:
    out: list[str] = []
    ops: list[str] = []
    for tok in re.findall(r"\d+\.?\d*|[-+*/^()]", expr):
        if tok in OPS:
            p, assoc, _ = OPS[tok]
            while ops and ops[-1] in OPS and (
                    OPS[ops[-1]][0] > p or (OPS[ops[-1]][0] == p and assoc == "L")):
                out.append(ops.pop())
            ops.append(tok)
        elif tok == "(":
            ops.append(tok)
        elif tok == ")":
            while ops and ops[-1] != "(":
                out.append(ops.pop())
            if not ops:
                raise ValueError("mismatched parentheses")
            ops.pop()
        else:
            out.append(tok)
    while ops:
        if ops[-1] == "(":
            raise ValueError("mismatched parentheses")
        out.append(ops.pop())
    return out


def evaluate(expr: str) -> float:
    return evaluate_rpn(to_rpn(expr))


def check() -> None:
    assert is_balanced("np.array([[1, 2], [3, 4]])") and not is_balanced("([)]")
    assert is_balanced("") and first_error(")") == 0 and first_error("a(b[c") == 1
    assert first_error("{[()]}x]") == 7
    assert evaluate_rpn(["3", "4", "+", "2", "*"]) == 14
    assert evaluate_rpn(["10", "4", "-"]) == 6 and evaluate_rpn(["8", "2", "/"]) == 4
    assert to_rpn("3 + 4 * 2 / (1 - 5)") == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]
    assert evaluate("3 + 4 * 2 / (1 - 5)") == 1.0
    assert evaluate("(3 + 4) * 2") == 14 and evaluate("10 - 4 - 3") == 3
    assert evaluate("2 ^ 3 ^ 2") == 512
    for bad in (lambda: evaluate_rpn(["1", "+"]), lambda: evaluate_rpn(["1", "2"]),
                lambda: to_rpn("(1 + 2")):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError


if __name__ == "__main__":
    check()
    print("P04: all checks passed")
