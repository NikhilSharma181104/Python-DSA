# ============================================================
# Fenwick Tree (Binary Indexed Tree — BIT)
# ============================================================
# Compact implicit tree stored as a 1-indexed array.
# Each position i covers the range determined by its lowest set bit.
#
# lowbit(i) = i & (-i)
#
# UPDATE  (add delta at i): move UP   by adding lowbit(i)
# PREFIX  (sum [1..i]):     move DOWN by subtracting lowbit(i)
#
# Update i=5 (n=8):
#   5(0101) → 6(0110) → 8(1000) → stop
# Prefix(6):
#   6(0110) → sum tree[6]
#   4(0100) → sum tree[4]
#   0       → stop
#
# Time: O(log n) per operation   Space: O(n)
# ============================================================

from typing import List


# ----------------------------------------------------------
# Basic BIT — Point Update + Prefix/Range Sum Query
# ----------------------------------------------------------
class FenwickTree:
    """1-indexed Fenwick tree for prefix sums."""

    def __init__(self, n: int):
        self.n    = n
        self.tree = [0] * (n + 1)   # 1-indexed

    @classmethod
    def from_array(cls, nums: List[int]) -> "FenwickTree":
        """Build in O(n) using the efficient construction."""
        ft = cls(len(nums))
        for i, v in enumerate(nums):
            ft.add(i + 1, v)         # O(log n) each → total O(n log n)
        return ft
        # O(n) build: set each tree[i], then propagate to parent
        # ft.tree[1:] = nums
        # for i in range(1, ft.n+1):
        #     j = i + (i & -i)
        #     if j <= ft.n: ft.tree[j] += ft.tree[i]

    def add(self, i: int, delta: int) -> None:
        """Add delta to position i (1-indexed). O(log n)."""
        while i <= self.n:
            self.tree[i] += delta
            i            += i & (-i)    # move to next ancestor

    def prefix(self, i: int) -> int:
        """Sum of [1..i] (1-indexed). O(log n)."""
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)               # move to previous sub-problem
        return s

    def query(self, l: int, r: int) -> int:
        """Sum of [l..r] (0-indexed, inclusive). O(log n)."""
        return self.prefix(r + 1) - (self.prefix(l) if l > 0 else 0)

    def update(self, i: int, val: int, old: int) -> None:
        """Set position i (0-indexed) to val (delta = val - old)."""
        self.add(i + 1, val - old)


# ----------------------------------------------------------
# BIT for Range Update + Range Query (using two BITs)
# ----------------------------------------------------------
# To add v to [l..r]:  D.add(l, v); D.add(r+1, -v)
# Sum [1..i]:           D.prefix(i)*i - E.prefix(i)
# where D stores the difference array and E stores i-weighted diffs.
# ----------------------------------------------------------
class FenwickTreeRangeUpdate:
    """
    Supports:
      range_add(l, r, val)  — add val to [l..r]  (1-indexed)
      prefix_sum(i)         — sum of [1..i]       (1-indexed)
      query(l, r)           — sum of [l..r]       (1-indexed)
    """

    def __init__(self, n: int):
        self.n = n
        self.D = [0] * (n + 2)   # difference BIT
        self.E = [0] * (n + 2)   # i-weighted BIT

    def _add(self, tree: List[int], i: int, v: int) -> None:
        while i <= self.n:
            tree[i] += v
            i       += i & (-i)

    def _prefix(self, tree: List[int], i: int) -> int:
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & (-i)
        return s

    def range_add(self, l: int, r: int, val: int) -> None:
        """Add val to all elements in [l..r] (1-indexed)."""
        self._add(self.D, l,     val)
        self._add(self.D, r + 1, -val)
        self._add(self.E, l,     val * (l - 1))
        self._add(self.E, r + 1, -val * r)

    def prefix_sum(self, i: int) -> int:
        """Sum of [1..i] (1-indexed)."""
        return self._prefix(self.D, i) * i - self._prefix(self.E, i)

    def query(self, l: int, r: int) -> int:
        """Sum of [l..r] (1-indexed)."""
        return self.prefix_sum(r) - self.prefix_sum(l - 1)


# ----------------------------------------------------------
# LC 307: Range Sum Query — Mutable  (Medium)
# ----------------------------------------------------------
class NumArray:
    """
    >>> na = NumArray([1,3,5])
    >>> na.sumRange(0,2)
    9
    >>> na.update(1,2)
    >>> na.sumRange(0,2)
    8
    """
    def __init__(self, nums: List[int]):
        self._nums = nums[:]
        self._bit  = FenwickTree.from_array(nums)

    def update(self, index: int, val: int) -> None:
        self._bit.add(index + 1, val - self._nums[index])
        self._nums[index] = val

    def sumRange(self, left: int, right: int) -> int:
        return self._bit.query(left, right)


# ----------------------------------------------------------
# Count Inversions using BIT
# ----------------------------------------------------------
# An inversion is a pair (i, j) where i < j and arr[i] > arr[j].
# Use coordinate compression + BIT:
#   Process elements left to right.
#   For each element x, count how many already-inserted elements > x.
#   = (elements inserted so far) - prefix(rank(x))
# ----------------------------------------------------------
def count_inversions(arr: List[int]) -> int:
    """
    Count inversions in arr using BIT + coordinate compression.

    >>> count_inversions([3,1,2])
    2
    >>> count_inversions([1,2,3])
    0
    >>> count_inversions([3,2,1])
    3
    """
    # Coordinate compression
    sorted_unique = sorted(set(arr))
    rank          = {v: i + 1 for i, v in enumerate(sorted_unique)}
    n             = len(sorted_unique)

    bit     = FenwickTree(n)
    inv     = 0
    for idx, x in enumerate(arr):
        r    = rank[x]
        # Elements inserted so far with rank > r = total_inserted - prefix(r)
        inv += idx - bit.prefix(r)
        bit.add(r, 1)

    return inv


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums = [1, 3, 2, 7, 9, 11, 0, 5]
    print("=" * 55)
    print("FenwickTree — Point Update + Range Sum")
    print("=" * 55)
    ft = FenwickTree.from_array(nums)
    cases = [(0,7,38),(2,5,29),(0,0,1),(4,4,9),(3,6,27)]
    for l, r, exp in cases:
        v = ft.query(l, r)
        print(f"  sum[{l}..{r}] = {v}  {'✓' if v==exp else '✗'}")

    ft.update(4, 6, 9)   # change index 4 from 9 to 6
    print(f"\n  After update(4, 6):")
    for l, r, exp in [(0,7,35),(2,5,26)]:
        v = ft.query(l, r)
        print(f"  sum[{l}..{r}] = {v}  exp={exp}  {'✓' if v==exp else '✗'}")

    print("\n" + "=" * 55)
    print("FenwickTreeRangeUpdate — Range Add + Range Query")
    print("=" * 55)
    ft2 = FenwickTreeRangeUpdate(8)
    for i, v in enumerate(nums, 1):
        ft2.range_add(i, i, v)             # initialise
    print(f"  Initial sum[1..8] = {ft2.query(1,8)}  (exp 38)  "
          f"{'✓' if ft2.query(1,8)==38 else '✗'}")
    ft2.range_add(3, 6, 3)                 # add 3 to indices 3..6 (1-indexed)
    print(f"  After range_add(3,6,3): sum[3..6] = {ft2.query(3,6)}  "
          f"(exp 29+12={41})  {'✓' if ft2.query(3,6)==41 else '✗'}")

    print("\n" + "=" * 55)
    print("LC 307 — NumArray")
    print("=" * 55)
    na = NumArray([1, 3, 5])
    print(f"  sumRange(0,2) = {na.sumRange(0,2)}  (exp 9)  "
          f"{'✓' if na.sumRange(0,2)==9 else '✗'}")
    na.update(1, 2)
    print(f"  after update(1,2): sumRange(0,2) = {na.sumRange(0,2)}  "
          f"(exp 8)  {'✓' if na.sumRange(0,2)==8 else '✗'}")

    print("\n" + "=" * 55)
    print("Count Inversions")
    print("=" * 55)
    for arr, exp in [([3,1,2],2),([1,2,3],0),([3,2,1],3),([2,4,1,3,5],3)]:
        r = count_inversions(arr)
        print(f"  {arr} → {r} inversions  {'✓' if r==exp else '✗'}")
