"""P05 — Counting Grid Paths (solution).

Reasoning
---------
The last move into (i, j) comes from (i-1, j) or (i, j-1), and these sets of
paths are disjoint: paths(i, j) = paths(i-1, j) + paths(i, j-1).
Naive recursion recomputes the same sub-problems exponentially often (the
number of calls is ~ 2× the answer itself: C(22, 11) = 705 432 paths for
12×12). Memoisation computes each of the m·n states once → O(m n).

Closed form: a path is a sequence of (m-1) downs and (n-1) rights in any
order: C(m+n-2, m-1) sequences.

Random walk: paths are NOT equally likely. Once the robot reaches the last row
or column it has only one choice, so paths hugging the border are more
probable. Through the centre (2, 2) of 5×5: counting gives
C(4,2)·C(4,2)/C(8,4) = 36/70 ≈ 0.514, but the random walk passes there with
probability C(4,2)/2⁴ = 6/16 = 0.375 (the first 4 moves always have two
choices).

Min-cost path: cost(i, j) = c[i][j] + min(cost(i-1, j), cost(i, j-1)); store
the argmin to reconstruct the path backwards.

Complexity
----------
recursive O(2^(m+n)) time; memo O(m n) time and space; DP O(m n) time,
O(n) space with a single rolling row.

Edge cases
----------
blocked start/end → 0; 1×1 free grid → 1; a disconnecting wall → 0.
"""

from __future__ import annotations

import math
import random
from functools import lru_cache


def paths_recursive(m: int, n: int) -> int:
    if m == 1 or n == 1:
        return 1
    return paths_recursive(m - 1, n) + paths_recursive(m, n - 1)


def paths_memo(m: int, n: int) -> int:
    @lru_cache(maxsize=None)
    def go(i: int, j: int) -> int:
        if i == 1 or j == 1:
            return 1
        return go(i - 1, j) + go(i, j - 1)
    return go(m, n)


def paths_dp(grid: list[str]) -> int:
    n = len(grid[0])
    row = [0] * n                    # rolling row: O(n) memory
    for i, line in enumerate(grid):
        for j, cell in enumerate(line):
            if cell == "#":
                row[j] = 0
            elif i == 0 and j == 0:
                row[j] = 1
            else:
                row[j] = row[j] + (row[j - 1] if j > 0 else 0)
    return row[-1]


def random_walk_hits(m: int, n: int, target: tuple[int, int],
                     trials: int = 50_000, seed: int = 0) -> float:
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        i = j = 0
        seen = (i, j) == target
        while (i, j) != (m - 1, n - 1):
            if i == m - 1:
                j += 1
            elif j == n - 1:
                i += 1
            elif rng.random() < 0.5:
                i += 1
            else:
                j += 1
            seen = seen or (i, j) == target
        hits += seen
    return hits / trials


def min_cost_path(cost: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    m, n = len(cost), len(cost[0])
    best = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            prev = [best[a][b] for a, b in ((i - 1, j), (i, j - 1)) if a >= 0 and b >= 0]
            best[i][j] = cost[i][j] + (min(prev) if prev else 0)
    path = [(m - 1, n - 1)]
    i, j = m - 1, n - 1
    while (i, j) != (0, 0):
        if i > 0 and (j == 0 or best[i - 1][j] <= best[i][j - 1]):
            i -= 1
        else:
            j -= 1
        path.append((i, j))
    return best[-1][-1], path[::-1]


def check() -> None:
    assert paths_dp(["...", ".#.", "..."]) == 2
    assert paths_recursive(5, 5) == paths_memo(5, 5) == math.comb(8, 4) == 70
    for m, n in [(1, 1), (1, 7), (3, 7), (12, 12), (20, 15)]:
        assert paths_memo(m, n) == math.comb(m + n - 2, m - 1) == paths_dp(["." * n] * m)
    assert paths_dp(["#.", ".."]) == 0 and paths_dp(["..", ".#"]) == 0
    assert paths_dp(["...", "###", "..."]) == 0 and paths_dp(["."]) == 1
    through_centre = math.comb(4, 2) * math.comb(4, 2) / math.comb(8, 4)
    walk = random_walk_hits(5, 5, (2, 2))
    assert abs(through_centre - 36 / 70) < 1e-12 and abs(walk - 0.375) < 0.01
    cost = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    total, path = min_cost_path(cost)
    assert total == 7 and sum(cost[i][j] for i, j in path) == 7
    assert path[0] == (0, 0) and path[-1] == (2, 2)


if __name__ == "__main__":
    check()
    print("P05: all checks passed")
