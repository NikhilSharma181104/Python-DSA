# ============================================================
# Count of Smaller Numbers After Self  (LeetCode 315 - Hard)
# ============================================================
# For each nums[i], count elements smaller than it to its right.
#
# BIT + Coordinate Compression approach:
#   Process elements RIGHT to LEFT.
#   For each element x:
#     1. Query BIT for prefix sum up to rank(x) - 1
#        (= count of smaller elements already inserted)
#     2. Insert x into BIT at rank(x).
#
# Why right to left? We want "elements to the right that are smaller".
# By processing right to left, when we query rank(x)-1, all already-
# inserted elements ARE to the right of x.
#
# nums = [5,2,6,1]:
#   Coordinate compress: 1→1, 2→2, 5→3, 6→4
#   i=3 (1): query rank 0 = 0,  insert rank 1  → counts=[0]
#   i=2 (6): query rank 3 = 1,  insert rank 4  → counts=[1,0]
#   i=1 (2): query rank 1 = 1,  insert rank 2  → counts=[1,1,0]
#   i=0 (5): query rank 2 = 2,  insert rank 3  → counts=[2,1,1,0]
#   Answer: [2,1,1,0] ✓
#
# Time: O(n log n)  Space: O(n)
# ============================================================

from typing import List


def count_smaller(nums: List[int]) -> List[int]:
    """
    >>> count_smaller([5,2,6,1])
    [2, 1, 1, 0]
    >>> count_smaller([-1])
    [0]
    >>> count_smaller([-1,-1])
    [0, 0]
    """
    # Coordinate compression
    sorted_unique = sorted(set(nums))
    rank          = {v: i + 1 for i, v in enumerate(sorted_unique)}
    n_ranks       = len(sorted_unique)

    # BIT
    bit = [0] * (n_ranks + 1)

    def add(i: int) -> None:
        while i <= n_ranks:
            bit[i] += 1
            i      += i & (-i)

    def prefix(i: int) -> int:
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & (-i)
        return s

    counts = [0] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        r          = rank[nums[i]]
        counts[i]  = prefix(r - 1)   # elements strictly smaller
        add(r)

    return counts


if __name__ == "__main__":
    cases = [
        ([5,2,6,1],   [2,1,1,0]),
        ([-1],        [0]),
        ([-1,-1],     [0,0]),
        ([2,0,1],     [2,0,0]),
    ]
    for nums, exp in cases:
        r = count_smaller(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")
