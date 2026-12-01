# ============================================================
# Range Sum Query — Mutable  (LeetCode 307 - Medium)
# ============================================================
# Handle update(i, val) and sumRange(l, r) on a mutable array.
#
# Three approaches with increasing efficiency:
#   Naive:         O(1) update, O(n) query
#   Prefix sum:    O(n) update (rebuild), O(1) query
#   Fenwick Tree:  O(log n) both
#   Segment Tree:  O(log n) both
#
# Best choice: Fenwick Tree (simplest O(log n) solution).
#
# BIT approach:
#   Store actual values in nums[].
#   BIT tracks deltas from original values.
#   update(i, val): BIT.add(i+1, val - nums[i]); nums[i] = val
#   sumRange(l,r):  BIT.prefix(r+1) - BIT.prefix(l)
#
# Time: O(n) build, O(log n) update/query
# ============================================================

from typing import List


class NumArray:
    """
    >>> na = NumArray([1,3,5])
    >>> na.sumRange(0,2)
    9
    >>> na.update(1,2)
    >>> na.sumRange(0,2)
    8
    >>> na.sumRange(1,2)
    7
    """
    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.nums = nums[:]
        self.bit  = [0] * (self.n + 1)
        for i, v in enumerate(nums):
            self._add(i + 1, v)

    def _add(self, i: int, delta: int) -> None:
        while i <= self.n:
            self.bit[i] += delta
            i           += i & (-i)

    def _prefix(self, i: int) -> int:
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & (-i)
        return s

    def update(self, index: int, val: int) -> None:
        self._add(index + 1, val - self.nums[index])
        self.nums[index] = val

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix(right + 1) - self._prefix(left)


if __name__ == "__main__":
    print("=== Fenwick Tree approach ===")
    na = NumArray([1, 3, 5])
    ops = [
        ("sumRange", 0, 2, 9),
        ("update",   1, 2, None),
        ("sumRange", 0, 2, 8),
        ("sumRange", 1, 2, 7),
    ]
    for op in ops:
        if op[0] == "update":
            na.update(op[1], op[2])
            print(f"  update({op[1]}, {op[2]})")
        else:
            v = na.sumRange(op[1], op[2])
            print(f"  sumRange({op[1]},{op[2]}) = {v}  "
                  f"{'✓' if v==op[3] else '✗'}")

    print("\n=== Larger test ===")
    na2 = NumArray([9, -8])
    na2.update(0, 3)
    print(f"  update(0,3), sumRange(1,1) = {na2.sumRange(1,1)}  "
          f"{'✓' if na2.sumRange(1,1)==-8 else '✗'}")
    print(f"  sumRange(0,1) = {na2.sumRange(0,1)}  "
          f"{'✓' if na2.sumRange(0,1)==-5 else '✗'}")
