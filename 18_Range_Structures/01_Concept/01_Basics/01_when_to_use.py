# ============================================================
# Range Structures — When to Use What
# ============================================================
# Side-by-side: naive vs BIT vs Segment Tree on the same queries.
# Shows the O(n) → O(log n) improvement in practice.
# ============================================================

import time
import random
from typing import List


# ----------------------------------------------------------
# Naive (no structure) — O(n) per query, O(1) update
# ----------------------------------------------------------
class NaiveArray:
    def __init__(self, nums: List[int]):
        self.data = nums[:]

    def update(self, i: int, val: int) -> None:
        self.data[i] = val                          # O(1)

    def query(self, l: int, r: int) -> int:
        return sum(self.data[l:r+1])                # O(n)


# ----------------------------------------------------------
# Prefix Sum (static) — O(n) build, O(1) query, O(n) update
# ----------------------------------------------------------
class PrefixSum:
    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.pre  = [0] * (self.n + 1)
        for i, v in enumerate(nums):
            self.pre[i+1] = self.pre[i] + v

    def query(self, l: int, r: int) -> int:
        return self.pre[r+1] - self.pre[l]          # O(1)

    def update(self, i: int, val: int) -> None:
        # Rebuild entire prefix array — O(n)
        raise NotImplementedError("O(n) rebuild needed for updates")


# ----------------------------------------------------------
# Fenwick Tree (BIT) — O(log n) update and prefix query
# ----------------------------------------------------------
class FenwickTree:
    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.tree = [0] * (self.n + 1)
        for i, v in enumerate(nums):
            self._add(i + 1, v)

    def _add(self, i: int, delta: int) -> None:
        while i <= self.n:
            self.tree[i] += delta
            i            += i & (-i)        # move to parent

    def update(self, i: int, val: int) -> None:
        """Set index i (0-based) to val."""
        old = self.query(i, i)
        self._add(i + 1, val - old)

    def prefix(self, i: int) -> int:
        """Sum of [0..i] (0-based), O(log n)."""
        s, i = 0, i + 1
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)                   # move to predecessor
        return s

    def query(self, l: int, r: int) -> int:
        return self.prefix(r) - (self.prefix(l-1) if l > 0 else 0)


# ----------------------------------------------------------
# Segment Tree (sum) — O(log n) update and range query
# ----------------------------------------------------------
class SegmentTree:
    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.tree = [0] * (4 * self.n)
        if nums:
            self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums: List[int], node: int, l: int, r: int) -> None:
        if l == r:
            self.tree[node] = nums[l]
            return
        mid = (l + r) // 2
        self._build(nums, 2*node,   l,     mid)
        self._build(nums, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def update(self, i: int, val: int,
               node: int = 1, l: int = 0, r: int = -1) -> None:
        if r == -1: r = self.n - 1
        if l == r:
            self.tree[node] = val
            return
        mid = (l + r) // 2
        if i <= mid: self.update(i, val, 2*node,   l,     mid)
        else:        self.update(i, val, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def query(self, ql: int, qr: int,
              node: int = 1, l: int = 0, r: int = -1) -> int:
        if r == -1: r = self.n - 1
        if ql > r or qr < l: return 0
        if ql <= l and r <= qr: return self.tree[node]
        mid = (l + r) // 2
        return (self.query(ql, qr, 2*node,   l,     mid) +
                self.query(ql, qr, 2*node+1, mid+1, r))


# ----------------------------------------------------------
# Decision guide
# ----------------------------------------------------------
def decision_guide() -> None:
    print("""
=== Which Range Structure to Use? ===

  PREFIX SUM (static):
    ✓ No updates after build
    ✓ Only range sum queries
    ✓ O(1) query, O(n) build
    ✗ Any update → O(n) rebuild

  FENWICK TREE (BIT):
    ✓ Point updates + prefix/range sum
    ✓ Simpler code than Segment Tree
    ✓ O(log n) update & query
    ✗ Only works for invertible operations (sum, XOR)
    ✗ Cannot do range min/max
    ✗ Range updates need two BITs

  SEGMENT TREE:
    ✓ Any range aggregate (sum, min, max, GCD, …)
    ✓ Range updates with lazy propagation
    ✓ O(log n) for everything
    ✗ More code, 4× space overhead

  Decision:
    only sum + no range update  →  BIT
    min/max/GCD or range update →  Segment Tree
    static queries only         →  Prefix Sum
    """)


# ----------------------------------------------------------
# Correctness verification
# ----------------------------------------------------------
def verify_all() -> None:
    nums = [1, 3, 2, 7, 9, 11, 0, 5]
    naive = NaiveArray(nums)
    bit   = FenwickTree(nums)
    seg   = SegmentTree(nums)

    print("=== Correctness Check ===")
    test_queries = [(0,7),(2,5),(0,0),(3,3),(1,6)]
    all_ok = True
    for l, r in test_queries:
        expected = naive.query(l, r)
        b = bit.query(l, r)
        s = seg.query(l, r)
        ok = b == expected and s == expected
        if not ok: all_ok = False
        print(f"  query({l},{r}): naive={expected}  BIT={b}  Seg={s}  "
              f"{'✓' if ok else '✗'}")

    # Update index 4 → 6
    naive.update(4, 6); bit.update(4, 6); seg.update(4, 6)
    print("\n  After update(4, 6):")
    for l, r in [(0,7),(2,5)]:
        expected = naive.query(l, r)
        b = bit.query(l, r)
        s = seg.query(l, r)
        ok = b == expected and s == expected
        if not ok: all_ok = False
        print(f"  query({l},{r}): naive={expected}  BIT={b}  Seg={s}  "
              f"{'✓' if ok else '✗'}")

    print(f"\n  All correct: {'✓' if all_ok else '✗'}")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    decision_guide()
    verify_all()
