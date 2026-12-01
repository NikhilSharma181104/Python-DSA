# ============================================================
# Falling Squares  (LeetCode 699 - Hard)
# ============================================================
# Squares fall onto an infinite number line. Each square has
# (left, size). After each square lands, return the max height
# of any stack of squares.
#
# A square [left, size] occupies [left, left+size).
# It lands ON TOP of any squares it overlaps.
#
# Lazy Segment Tree approach (range max + range set):
#   For each square [l, r) with size s:
#     1. Query max height in [l, r-1] → base
#     2. New height = base + s
#     3. Range-set [l, r-1] to new_height (if taller)
#     4. Global max = max over all positions
#
# Since positions can be huge, use coordinate compression first.
#
# Simpler O(n²) approach for clarity:
#   For each new square, scan all previous squares to find overlap.
#   heights[i] = max height after square i lands.
#
# positions = [[1,2],[2,3],[6,1]]:
#   Square 1: [1,3), height=2 → max=2
#   Square 2: [2,5), base=max(height of [2,5))=2, height=5 → max=5
#   Square 3: [6,7), base=0, height=1 → max=5
#   Answer: [2,5,5] ✓
#
# Time: O(n²) naive, O(n log n) with seg tree  Space: O(n)
# ============================================================

from typing import List


# ----------------------------------------------------------
# O(n²) Naive approach
# ----------------------------------------------------------
def falling_squares_naive(positions: List[List[int]]) -> List[int]:
    """
    >>> falling_squares_naive([[1,2],[2,3],[6,1]])
    [2, 5, 5]
    >>> falling_squares_naive([[100,100],[200,100]])
    [100, 100]
    """
    intervals: List[List[int]] = []   # (left, right_exclusive, height)
    global_max = 0
    result     = []

    for left, size in positions:
        right = left + size
        base  = 0

        # Find base: max height of all overlapping squares
        for il, ir, ih in intervals:
            if left < ir and right > il:   # overlap
                base = max(base, ih)

        new_h = base + size
        intervals.append([left, right, new_h])
        global_max = max(global_max, new_h)
        result.append(global_max)

    return result


# ----------------------------------------------------------
# O(n log n) with Coordinate-Compressed Lazy Segment Tree
# ----------------------------------------------------------
class _LazyMaxSegTree:
    """Range-set, range-max query with lazy propagation."""
    def __init__(self, n: int):
        self.n    = n
        self.tree = [0] * (4 * n)
        self.lazy = [-1] * (4 * n)    # -1 = no pending set

    def _push_down(self, node):
        if self.lazy[node] >= 0:
            for child in (2*node, 2*node+1):
                self.tree[child] = max(self.tree[child], self.lazy[node])
                if self.lazy[child] < self.lazy[node]:
                    self.lazy[child] = self.lazy[node]
            self.lazy[node] = -1

    def range_set_max(self, ul, ur, val, node=1, l=0, r=-1):
        """Set all positions in [ul..ur] to max(current, val)."""
        if r < 0: r = self.n - 1
        if ur < l or r < ul: return
        if ul <= l and r <= ur:
            self.tree[node] = max(self.tree[node], val)
            self.lazy[node] = max(self.lazy[node], val)
            return
        self._push_down(node)
        mid = (l + r) >> 1
        self.range_set_max(ul, ur, val, 2*node,   l,     mid)
        self.range_set_max(ul, ur, val, 2*node+1, mid+1, r)
        self.tree[node] = max(self.tree[2*node], self.tree[2*node+1])

    def range_max(self, ql, qr, node=1, l=0, r=-1) -> int:
        if r < 0: r = self.n - 1
        if ql > r or qr < l: return 0
        if ql <= l and r <= qr: return self.tree[node]
        self._push_down(node)
        mid = (l + r) >> 1
        return max(self.range_max(ql, qr, 2*node,   l,     mid),
                   self.range_max(ql, qr, 2*node+1, mid+1, r))


def falling_squares_segtree(positions: List[List[int]]) -> List[int]:
    """
    O(n log n) using coordinate compression + lazy segment tree.

    >>> falling_squares_segtree([[1,2],[2,3],[6,1]])
    [2, 5, 5]
    >>> falling_squares_segtree([[100,100],[200,100]])
    [100, 100]
    """
    # Coordinate compression
    coords = sorted(set(
        x for l, s in positions for x in (l, l + s - 1)
    ))
    rank   = {v: i for i, v in enumerate(coords)}
    n      = len(coords)
    seg    = _LazyMaxSegTree(n)

    global_max = 0
    result     = []

    for left, size in positions:
        right  = left + size - 1    # inclusive right
        rl, rr = rank[left], rank[right]

        base   = seg.range_max(rl, rr)
        new_h  = base + size
        seg.range_set_max(rl, rr, new_h)
        global_max = max(global_max, new_h)
        result.append(global_max)

    return result


if __name__ == "__main__":
    cases = [
        ([[1,2],[2,3],[6,1]], [2,5,5]),
        ([[100,100],[200,100]], [100,100]),
        ([[1,5],[2,2],[7,5]], [5,5,5]),
    ]
    print("=== Naive O(n²) ===")
    for positions, exp in cases:
        r = falling_squares_naive([p[:] for p in positions])
        print(f"  {positions} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Lazy Segment Tree O(n log n) ===")
    for positions, exp in cases:
        r = falling_squares_segtree([p[:] for p in positions])
        print(f"  {positions} → {r}  {'✓' if r==exp else '✗'}")
