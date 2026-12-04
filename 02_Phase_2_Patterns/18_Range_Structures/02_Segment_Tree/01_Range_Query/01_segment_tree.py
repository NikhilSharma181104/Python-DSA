# ============================================================
# Segment Tree — Range Query + Point Update
# ============================================================
# Binary tree where node i covers subarray [l..r].
# Children: left = 2i, right = 2i+1.  Root = node 1.
# tree[i] stores aggregate (sum/min/max) of its range.
#
# Build:  O(n)
# Update: O(log n)
# Query:  O(log n)
# Space:  O(4n)
#
# Query decomposition — at most 4·log(n) nodes visited:
#   No overlap  → return identity immediately
#   Full cover  → return node value immediately
#   Partial     → recurse both children, merge
# ============================================================

from typing import List, Callable
from math import gcd


# ----------------------------------------------------------
# Generic Segment Tree (works for sum, min, max, GCD, XOR…)
# ----------------------------------------------------------
class SegmentTree:
    """
    Generic segment tree over a list of integers.

    Parameters
    ----------
    nums  : initial array
    func  : merge function  (e.g. operator.add, min, max)
    identity : identity value for func (0 for sum, float('inf') for min, etc.)
    """

    def __init__(self, nums: List[int],
                 func: Callable = lambda a, b: a + b,
                 identity: int = 0):
        self.n        = len(nums)
        self.func     = func
        self.identity = identity
        self.tree     = [identity] * (4 * self.n)
        if nums:
            self._build(nums, 1, 0, self.n - 1)

    # ----------------------------------------------------------
    # Build: bottom-up, O(n)
    # ----------------------------------------------------------
    def _build(self, nums: List[int], node: int, l: int, r: int) -> None:
        if l == r:
            self.tree[node] = nums[l]
            return
        mid = (l + r) >> 1
        self._build(nums, 2*node,   l,     mid)
        self._build(nums, 2*node+1, mid+1, r)
        self._pull(node)

    def _pull(self, node: int) -> None:
        self.tree[node] = self.func(self.tree[2*node], self.tree[2*node+1])

    # ----------------------------------------------------------
    # Point update: set arr[i] = val, O(log n)
    # ----------------------------------------------------------
    def update(self, i: int, val: int,
               node: int = 1, l: int = 0, r: int = -1) -> None:
        if r < 0: r = self.n - 1
        if l == r:
            self.tree[node] = val
            return
        mid = (l + r) >> 1
        if i <= mid: self.update(i, val, 2*node,   l,     mid)
        else:        self.update(i, val, 2*node+1, mid+1, r)
        self._pull(node)

    # ----------------------------------------------------------
    # Range query: aggregate over [ql..qr], O(log n)
    # ----------------------------------------------------------
    def query(self, ql: int, qr: int,
              node: int = 1, l: int = 0, r: int = -1) -> int:
        if r < 0: r = self.n - 1
        if ql > r or qr < l:              # no overlap
            return self.identity
        if ql <= l and r <= qr:           # full coverage
            return self.tree[node]
        mid = (l + r) >> 1
        return self.func(
            self.query(ql, qr, 2*node,   l,     mid),
            self.query(ql, qr, 2*node+1, mid+1, r)
        )


# ----------------------------------------------------------
# Specialised sum segment tree (cleaner API for LC 307)
# ----------------------------------------------------------
class SumSegTree:
    """Sum segment tree with clean public interface."""

    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.tree = [0] * (4 * self.n)
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, l, r):
        if l == r:
            self.tree[node] = nums[l]; return
        mid = (l + r) >> 1
        self._build(nums, 2*node,   l,     mid)
        self._build(nums, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def update(self, i, val, node=1, l=0, r=-1):
        if r < 0: r = self.n - 1
        if l == r:
            self.tree[node] = val; return
        mid = (l + r) >> 1
        if i <= mid: self.update(i, val, 2*node,   l,     mid)
        else:        self.update(i, val, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def query(self, ql, qr, node=1, l=0, r=-1):
        if r < 0: r = self.n - 1
        if ql > r or qr < l: return 0
        if ql <= l and r <= qr: return self.tree[node]
        mid = (l + r) >> 1
        return (self.query(ql, qr, 2*node,   l,     mid) +
                self.query(ql, qr, 2*node+1, mid+1, r))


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
        self._seg = SumSegTree(nums)

    def update(self, index: int, val: int) -> None:
        self._seg.update(index, val)

    def sumRange(self, left: int, right: int) -> int:
        return self._seg.query(left, right)


# ----------------------------------------------------------
# Min Segment Tree example
# ----------------------------------------------------------
class MinSegTree(SegmentTree):
    def __init__(self, nums: List[int]):
        super().__init__(nums, func=min, identity=float('inf'))


# ----------------------------------------------------------
# Max Segment Tree example
# ----------------------------------------------------------
class MaxSegTree(SegmentTree):
    def __init__(self, nums: List[int]):
        super().__init__(nums, func=max, identity=float('-inf'))


# ----------------------------------------------------------
# Iterative (bottom-up) Segment Tree — faster in practice
# ----------------------------------------------------------
class IterativeSegTree:
    """
    Iterative segment tree for sum queries.
    Uses indices n..2n-1 for leaves (n = next power of 2 ≥ len).
    O(n) build, O(log n) update/query, simpler inner loops.
    """
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        # Size to next power of 2
        self.size = 1
        while self.size < self.n:
            self.size <<= 1
        self.tree = [0] * (2 * self.size)
        for i, v in enumerate(nums):
            self.tree[self.size + i] = v
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2*i] + self.tree[2*i+1]

    def update(self, i: int, val: int) -> None:
        """Set position i to val."""
        i += self.size
        self.tree[i] = val
        while i > 1:
            i >>= 1
            self.tree[i] = self.tree[2*i] + self.tree[2*i+1]

    def query(self, l: int, r: int) -> int:
        """Sum of [l..r] (0-indexed, inclusive)."""
        res = 0
        l += self.size
        r += self.size + 1
        while l < r:
            if l & 1: res += self.tree[l]; l += 1
            if r & 1: r  -= 1; res += self.tree[r]
            l >>= 1; r >>= 1
        return res


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums = [1, 3, 2, 7, 9, 11, 0, 5]
    print("=" * 55)
    print("Generic Segment Tree — Sum")
    print("=" * 55)
    st = SegmentTree(nums)
    queries = [(0,7,38),(2,5,29),(0,0,1),(4,4,9),(3,6,27)]
    for l, r, exp in queries:
        res = st.query(l, r)
        print(f"  sum[{l}..{r}] = {res}  {'✓' if res==exp else '✗'}")

    st.update(4, 6)   # change 9 → 6
    print(f"\n  After update(4, 6):")
    for l, r, exp in [(0,7,35),(2,5,26)]:
        res = st.query(l, r)
        print(f"  sum[{l}..{r}] = {res}  expected={exp}  "
              f"{'✓' if res==exp else '✗'}")

    print("\n" + "=" * 55)
    print("Generic Segment Tree — Min / Max")
    print("=" * 55)
    mn = MinSegTree(nums)
    mx = MaxSegTree(nums)
    for l, r in [(0,7),(2,5),(0,3)]:
        print(f"  [{l}..{r}]: min={mn.query(l,r)}  max={mx.query(l,r)}")

    print("\n" + "=" * 55)
    print("LC 307 — NumArray")
    print("=" * 55)
    na = NumArray([1,3,5])
    print(f"  sumRange(0,2) = {na.sumRange(0,2)}  (exp 9)  "
          f"{'✓' if na.sumRange(0,2)==9 else '✗'}")
    na.update(1, 2)
    print(f"  after update(1,2): sumRange(0,2) = {na.sumRange(0,2)}  "
          f"(exp 8)  {'✓' if na.sumRange(0,2)==8 else '✗'}")

    print("\n" + "=" * 55)
    print("Iterative Segment Tree (power-of-2)")
    print("=" * 55)
    ist = IterativeSegTree(nums)
    for l, r, exp in [(0,7,38),(2,5,29),(0,0,1)]:
        res = ist.query(l, r)
        print(f"  sum[{l}..{r}] = {res}  {'✓' if res==exp else '✗'}")
    ist.update(4, 6)
    print(f"  after update(4,6): sum[0..7] = {ist.query(0,7)}  "
          f"{'✓' if ist.query(0,7)==35 else '✗'}")

    print("\n" + "=" * 55)
    print("GCD Segment Tree")
    print("=" * 55)
    gcd_tree = SegmentTree([12, 8, 6, 4], func=gcd, identity=0)
    print(f"  GCD[0..3] = {gcd_tree.query(0,3)}  (exp 2)  "
          f"{'✓' if gcd_tree.query(0,3)==2 else '✗'}")
    print(f"  GCD[0..1] = {gcd_tree.query(0,1)}  (exp 4)  "
          f"{'✓' if gcd_tree.query(0,1)==4 else '✗'}")
