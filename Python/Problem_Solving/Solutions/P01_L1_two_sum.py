"""P01 — Two Sum (solution).

Reasoning
---------
There are n(n-1)/2 pairs → the brute force is O(n²). For each x we only need
to know whether target - x appeared before: a dict gives O(1) average lookup.
We check before inserting x so that an element is never paired with itself
([3], target 6 → None) while duplicates still work ([3, 3] → (0, 1)).

Two pointers (sorted list): if a[l] + a[r] < target, increasing l is the only
way to grow the sum; if it is larger, decrease r. Each step discards one
element → O(n) after an O(n log n) sort, O(1) extra space.

Complexity
----------
brute: O(n²) time, O(1) space. dict: O(n) time, O(n) space.

Edge cases
----------
no solution → None; duplicates; negatives; same element twice not allowed.
"""

from __future__ import annotations


def two_sum_brute(nums: list[int], target: int) -> tuple[int, int] | None:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for j, x in enumerate(nums):
        if target - x in seen:
            return (seen[target - x], j)
        seen[x] = j
    return None


def all_value_pairs(nums: list[int], target: int) -> set[tuple[int, int]]:
    seen: set[int] = set()
    pairs: set[tuple[int, int]] = set()
    for x in nums:
        if target - x in seen:
            pairs.add((min(x, target - x), max(x, target - x)))
        seen.add(x)
    return pairs


def two_sum_sorted(a: list[int], target: int) -> tuple[int, int] | None:
    l, r = 0, len(a) - 1
    while l < r:
        s = a[l] + a[r]
        if s == target:
            return (l, r)
        if s < target:
            l += 1
        else:
            r -= 1
    return None


def check() -> None:
    import random
    assert two_sum([2, 7, 11, 15], 9) == (0, 1) == two_sum_brute([2, 7, 11, 15], 9)
    assert two_sum([3, 3], 6) == (0, 1) and two_sum([3], 6) is None
    assert two_sum([-4, 10, 1, 8], 4) == (0, 3)
    prices = [12.5, 40, 33, 60, 87.5]
    i, j = two_sum(prices, 100)
    assert prices[i] + prices[j] == 100
    assert all_value_pairs([1, 5, 3, 3, 4, 2, 5], 6) == {(1, 5), (3, 3), (2, 4)}
    assert two_sum_sorted([1, 2, 4, 7, 11], 15) == (2, 4)
    rng = random.Random(0)
    for _ in range(200):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 12))]
        t = rng.randint(-30, 30)
        assert (two_sum(nums, t) is None) == (two_sum_brute(nums, t) is None)
        res = two_sum(nums, t)
        if res:
            assert res[0] < res[1] and nums[res[0]] + nums[res[1]] == t


if __name__ == "__main__":
    check()
    print("P01: all checks passed")
