# ============================================================
# Range Sum Query — Immutable  (LeetCode 303 - Easy)
# ============================================================
# Given an integer array, handle multiple queries of the form
# sumRange(i, j) — return sum of arr[i..j].
# Array does NOT change between queries.
#
# Optimal: prefix sum array (O(n) build, O(1) per query).
#   prefix[i] = sum of arr[0..i-1]   (prefix[0] = 0)
#   sumRange(i, j) = prefix[j+1] - prefix[i]
#
# arr = [-2, 0, 3, -5, 2, -1]
# prefix = [0, -2, -2, 1, -4, -2, -3]
# sumRange(0,2) = prefix[3] - prefix[0] = 1 - 0 = 1  ✓
# sumRange(2,5) = prefix[6] - prefix[2] = -3 - (-2) = -1  ✓
#
# Time: O(n) build, O(1) query   Space: O(n)
# ============================================================

from typing import List


class NumArray:
    """
    >>> na = NumArray([-2,0,3,-5,2,-1])
    >>> na.sumRange(0,2)
    1
    >>> na.sumRange(2,5)
    -1
    >>> na.sumRange(0,5)
    -3
    """
    def __init__(self, nums: List[int]):
        self.pre = [0] * (len(nums) + 1)
        for i, v in enumerate(nums):
            self.pre[i + 1] = self.pre[i] + v

    def sumRange(self, left: int, right: int) -> int:
        return self.pre[right + 1] - self.pre[left]


if __name__ == "__main__":
    na = NumArray([-2, 0, 3, -5, 2, -1])
    cases = [(0,2,1),(2,5,-1),(0,5,-3),(1,3,-2),(1,1,0)]
    for l, r, exp in cases:
        v = na.sumRange(l, r)
        print(f"  sumRange({l},{r}) = {v}  {'✓' if v==exp else '✗'}")
