# ============================================================
# Segment Tree with Lazy Propagation
# ============================================================
# Enables O(log n) RANGE updates (not just point updates).
#
# Core idea: store a "pending tag" at each node.
# Don't push updates to children until you need to visit them.
#
# Push-down rule (for "add k to range"):
#   Apply tag to current node's aggregate: tree[v] += tag[v] * len
#   Forward tag to children:              tag[child] += tag[v]
#   Clear current tag:                    tag[v] = 0
#
# Two variants here:
#   LazyAddSegTree  — supports range-add + range-sum query
#   LazySetSegTree  — supports range-set + range-sum query
# ============================================================

from typing import List


# ----------------------------------------------------------
# Variant 1: Range Add + Range Sum Query
# ----------------------------------------------------------
class LazyAddSegTree:
    """
    Supports:
      range_add(l, r, val)  — add val to all elements in [l..r]
      query_sum(l, r)       — sum of elements in [l..r]
      point_update(i, val)  — set arr[i] = val
    """

    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.tree = [0] * (4 * self.n)   # aggregate sums
        self.lazy = [0] * (4 * self.n)   # pending add tags
        if nums:
            self._build(nums, 1, 0, self.n - 1)

    # ---- Build ----
    def _build(self, nums, node, l, r):
        if l == r:
            self.tree[node] = nums[l]; return
        mid = (l + r) >> 1
        self._build(nums, 2*node,   l,     mid)
        self._build(nums, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    # ---- Push Down ----
    def _push_down(self, node, l, r):
        if self.lazy[node] != 0:
            mid = (l + r) >> 1
            # Apply pending tag to left child
            self.tree[2*node]   += self.lazy[node] * (mid - l + 1)
            self.lazy[2*node]   += self.lazy[node]
            # Apply pending tag to right child
            self.tree[2*node+1] += self.lazy[node] * (r - mid)
            self.lazy[2*node+1] += self.lazy[node]
            # Clear tag
            self.lazy[node] = 0

    # ---- Range Update: add val to [ul..ur] ----
    def range_add(self, ul: int, ur: int, val: int,
                  node: int = 1, l: int = 0, r: int = -1) -> None:
        if r < 0: r = self.n - 1
        if ur < l or r < ul: return                   # no overlap
        if ul <= l and r <= ur:                        # full coverage
            self.tree[node] += val * (r - l + 1)      # update aggregate
            self.lazy[node] += val                     # store tag
            return
        self._push_down(node, l, r)                    # partial: push first
        mid = (l + r) >> 1
        self.range_add(ul, ur, val, 2*node,   l,     mid)
        self.range_add(ul, ur, val, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    # ---- Range Query: sum of [ql..qr] ----
    def query_sum(self, ql: int, qr: int,
                  node: int = 1, l: int = 0, r: int = -1) -> int:
        if r < 0: r = self.n - 1
        if qr < l or r < ql: return 0
        if ql <= l and r <= qr: return self.tree[node]
        self._push_down(node, l, r)
        mid = (l + r) >> 1
        return (self.query_sum(ql, qr, 2*node,   l,     mid) +
                self.query_sum(ql, qr, 2*node+1, mid+1, r))

    # ---- Point Update ----
    def point_update(self, i: int, val: int,
                     node: int = 1, l: int = 0, r: int = -1) -> None:
        """Set arr[i] = val (not add; for compatibility)."""
        if r < 0: r = self.n - 1
        if l == r:
            self.tree[node] = val; self.lazy[node] = 0; return
        self._push_down(node, l, r)
        mid = (l + r) >> 1
        if i <= mid: self.point_update(i, val, 2*node,   l,     mid)
        else:        self.point_update(i, val, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]


# ----------------------------------------------------------
# Variant 2: Range Set + Range Sum Query
# ----------------------------------------------------------
class LazySetSegTree:
    """
    Supports:
      range_set(l, r, val)  — set all elements in [l..r] to val
      query_sum(l, r)       — sum of elements in [l..r]

    lazy[node] = -1 means "no pending set"; otherwise it's the set value.
    """
    _NO_OP = -1   # sentinel: no pending operation

    def __init__(self, nums: List[int]):
        self.n    = len(nums)
        self.tree = [0]          * (4 * self.n)
        self.lazy = [self._NO_OP] * (4 * self.n)
        if nums:
            self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, l, r):
        if l == r:
            self.tree[node] = nums[l]; return
        mid = (l + r) >> 1
        self._build(nums, 2*node,   l,     mid)
        self._build(nums, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def _push_down(self, node, l, r):
        if self.lazy[node] != self._NO_OP:
            mid = (l + r) >> 1
            v   = self.lazy[node]
            self.tree[2*node]    = v * (mid - l + 1)
            self.lazy[2*node]    = v
            self.tree[2*node+1]  = v * (r - mid)
            self.lazy[2*node+1]  = v
            self.lazy[node]      = self._NO_OP

    def range_set(self, ul: int, ur: int, val: int,
                  node: int = 1, l: int = 0, r: int = -1) -> None:
        if r < 0: r = self.n - 1
        if ur < l or r < ul: return
        if ul <= l and r <= ur:
            self.tree[node] = val * (r - l + 1)
            self.lazy[node] = val
            return
        self._push_down(node, l, r)
        mid = (l + r) >> 1
        self.range_set(ul, ur, val, 2*node,   l,     mid)
        self.range_set(ul, ur, val, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def query_sum(self, ql: int, qr: int,
                  node: int = 1, l: int = 0, r: int = -1) -> int:
        if r < 0: r = self.n - 1
        if qr < l or r < ql: return 0
        if ql <= l and r <= qr: return self.tree[node]
        self._push_down(node, l, r)
        mid = (l + r) >> 1
        return (self.query_sum(ql, qr, 2*node,   l,     mid) +
                self.query_sum(ql, qr, 2*node+1, mid+1, r))


# ----------------------------------------------------------
# LC 1109: Corporate Flight Bookings  (Medium)
# ----------------------------------------------------------
# bookings[i] = [first, last, seats]. Flight i in [1..n].
# Add seats to all flights in [first..last].
# Return total seats per flight.
# ----------------------------------------------------------
def corp_flight_bookings(bookings: List[List[int]], n: int) -> List[int]:
    """
    >>> corp_flight_bookings([[1,2,10],[2,3,20],[2,5,25]], 5)
    [10, 55, 45, 25, 25]
    >>> corp_flight_bookings([[1,3,100],[2,4,10],[1,4,5]], 4)
    [105, 115, 115, 15]
    """
    seg = LazyAddSegTree([0] * n)
    for first, last, seats in bookings:
        seg.range_add(first - 1, last - 1, seats)   # convert to 0-indexed
    return [seg.query_sum(i, i) for i in range(n)]


# ----------------------------------------------------------
# LC 732: My Calendar III  (Hard)
# ----------------------------------------------------------
# Count maximum k-booking (max simultaneous events) after each add.
# ----------------------------------------------------------
class MyCalendarThree:
    """
    Uses a lazy segment tree over compressed coordinates (dynamic).
    Here we use a simple dict-based coordinate-compressed tree.
    """

    def __init__(self):
        # Use a simple sorted-events approach for illustration
        self._tree: dict = {}   # node: (max_overlap, lazy_add)

    def _update(self, l: int, r: int, ul: int, ur: int,
                val: int, node: int = 1) -> None:
        if ur < l or r < ul: return
        if ul <= l and r <= ur:
            v, lz = self._tree.get(node, (0, 0))
            self._tree[node] = (v + val, lz + val)
            return
        mid = (l + r) >> 1
        self._update(l, mid,   ul, ur, val, 2*node)
        self._update(mid+1, r, ul, ur, val, 2*node+1)
        lv = self._tree.get(2*node,   (0, 0))[0]
        rv = self._tree.get(2*node+1, (0, 0))[0]
        lz = self._tree.get(node, (0, 0))[1]
        self._tree[node] = (max(lv, rv) + lz, lz)

    def book(self, start: int, end: int) -> int:
        self._update(0, 10**9, start, end - 1, 1)
        return self._tree.get(1, (0, 0))[0]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LazyAddSegTree — Range Add + Range Sum")
    print("=" * 55)
    arr = [1, 3, 2, 7, 9, 11, 0, 5]
    seg = LazyAddSegTree(arr)
    print(f"  Initial sum[0..7] = {seg.query_sum(0, 7)}  (exp 38)  "
          f"{'✓' if seg.query_sum(0,7)==38 else '✗'}")

    seg.range_add(2, 5, 3)   # add 3 to indices 2..5
    print(f"\n  After range_add(2,5,3):")
    cases = [(2,5,29+12),(0,7,38+12),(0,1,4),(6,7,5)]
    for l, r, exp in cases:
        v = seg.query_sum(l, r)
        print(f"  sum[{l}..{r}] = {v}  exp={exp}  {'✓' if v==exp else '✗'}")

    seg.range_add(0, 7, -1)  # subtract 1 from all
    print(f"\n  After range_add(0,7,-1):")
    v = seg.query_sum(0, 7)
    print(f"  sum[0..7] = {v}  exp={50-8}  {'✓' if v==42 else '✗'}")

    print("\n" + "=" * 55)
    print("LazySetSegTree — Range Set + Range Sum")
    print("=" * 55)
    seg2 = LazySetSegTree([1, 1, 1, 1, 1])
    seg2.range_set(1, 3, 5)
    print(f"  After set [1..3]=5: sum[0..4] = {seg2.query_sum(0,4)}  "
          f"(exp 1+5+5+5+1=17)  {'✓' if seg2.query_sum(0,4)==17 else '✗'}")
    seg2.range_set(0, 4, 2)
    print(f"  After set [0..4]=2: sum[0..4] = {seg2.query_sum(0,4)}  "
          f"(exp 10)  {'✓' if seg2.query_sum(0,4)==10 else '✗'}")

    print("\n" + "=" * 55)
    print("LC 1109 — Corporate Flight Bookings")
    print("=" * 55)
    for bookings, n, exp in [
        ([[1,2,10],[2,3,20],[2,5,25]], 5, [10,55,45,25,25]),
        ([[1,3,100],[2,4,10],[1,4,5]], 4, [105,115,115,15]),
    ]:
        r = corp_flight_bookings(bookings, n)
        print(f"  {bookings} → {r}  {'✓' if r==exp else '✗'}")
