"""S04 — Probability, Conditioning and Simulation (solution).

Mathematical reasoning
----------------------
Dice (36 equally likely outcomes):
a) sum = 7: (1,6)…(6,1) → 6/36 = 1/6.
b) given first = 3, only second = 4 works → 1/6.
c) given sum = 7, first = 3 is one of 6 outcomes → 1/6.
d) P(7 ∩ first=3) = 1/36 = (1/6)(1/6) → independent (surprising!).
   P(sum=8) = 5/36 but P(sum=8 | first=3) = 1/6 = 6/36 → NOT independent.

Birthday: P(shared) = 1 - Π_{k=0}^{n-1} (365-k)/365; first n above 50 % is 23
(≈ 50.7 %). For n > 365 it is 1 (pigeonhole).

Simulation precision: SE = sqrt(p(1-p)/N) ≤ 0.005 for p = 0.17 ⇔
N ≥ 0.17·0.83/0.005² ≈ 5 644. With N = 100 000, SE ≈ 0.0012.

HR: P(Yes) = 237/1470 ≈ 0.161; P(Yes | Sales) = 92/446 ≈ 0.206;
P(Sales | Yes) = 92/237 ≈ 0.388. The first conditional is the attrition RATE
of Sales (risk); the second is the SHARE of leavers coming from Sales, which
also depends on the department's size. R&D has 133 leavers (most leavers)
but a lower rate (≈ 0.138).

Monty Hall: staying wins iff the first pick was right: 1/3. Switching wins
otherwise: 2/3. The host's choice is informative because he never opens the
car door.

Complexity
----------
enumeration O(6^k); simulation O(N).

Edge cases
----------
conditioning on an empty event → ValueError (undefined); birthday n > 365 → 1.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import product
from typing import Callable

Outcome = tuple[int, int]
OUTCOMES = list(product(range(1, 7), repeat=2))


def prob(event: Callable[[Outcome], bool],
         given: Callable[[Outcome], bool] = lambda o: True) -> Fraction:
    space = [o for o in OUTCOMES if given(o)]
    if not space:
        raise ValueError("conditioning on an impossible event")
    return Fraction(sum(event(o) for o in space), len(space))


def simulate(event, given=lambda o: True, n: int = 100_000, seed: int = 0) -> float:
    rng = random.Random(seed)
    hits = total = 0
    for _ in range(n):
        o = (rng.randint(1, 6), rng.randint(1, 6))
        if given(o):
            total += 1
            hits += event(o)
    return hits / total


def p_shared_birthday(n: int, days: int = 365) -> float:
    if n > days:
        return 1.0
    p_distinct = 1.0
    for k in range(n):
        p_distinct *= (days - k) / days
    return 1 - p_distinct


def simulate_birthday(n: int, trials: int = 20_000, seed: int = 1) -> float:
    rng = random.Random(seed)
    return sum(len({rng.randrange(365) for _ in range(n)}) < n for _ in range(trials)) / trials


HR = {"Human Resources": (51, 12), "R&D": (828, 133), "Sales": (354, 92)}


def monty_hall(switch: bool, trials: int = 30_000, seed: int = 2) -> float:
    rng = random.Random(seed)
    wins = 0
    for _ in range(trials):
        car, pick = rng.randrange(3), rng.randrange(3)
        opened = rng.choice([d for d in range(3) if d not in (car, pick)])
        if switch:
            pick = next(d for d in range(3) if d not in (pick, opened))
        wins += pick == car
    return wins / trials


def check() -> None:
    s7 = lambda o: sum(o) == 7          # noqa: E731
    s8 = lambda o: sum(o) == 8          # noqa: E731
    f3 = lambda o: o[0] == 3            # noqa: E731
    assert prob(s7) == Fraction(1, 6) == prob(s7, f3) == prob(f3, s7)
    assert prob(lambda o: s7(o) and f3(o)) == prob(s7) * prob(f3)
    assert prob(s8, f3) != prob(s8)
    assert abs(simulate(s7) - 1 / 6) < 0.005 and abs(simulate(s7, f3) - 1 / 6) < 0.01
    first = next(n for n in range(1, 366) if p_shared_birthday(n) > 0.5)
    assert first == 23 and abs(p_shared_birthday(23) - 0.5073) < 1e-4
    assert abs(simulate_birthday(23) - p_shared_birthday(23)) < 0.02
    assert p_shared_birthday(400) == 1.0
    yes_total = sum(y for _, y in HR.values())
    total = sum(n + y for n, y in HR.values())
    assert abs(yes_total / total - 0.1612) < 1e-3
    assert abs(HR["Sales"][1] / sum(HR["Sales"]) - 0.2063) < 1e-3
    assert abs(HR["Sales"][1] / yes_total - 0.3882) < 1e-3
    assert abs(monty_hall(True) - 2 / 3) < 0.015 and abs(monty_hall(False) - 1 / 3) < 0.015
    try:
        prob(s7, lambda o: sum(o) == 13)
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("S04: all checks passed")
