# ============================================================
# My Calendar III  (LeetCode 732 - Hard)
# ============================================================
# Find the maximum k-booking (max simultaneous events) after
# each booking call.
#
# Two approaches:
#
# A) Difference Array + Sorted Map (O(n log n) per call):
#    Maintain a sorted dict of (time → delta).
#    book(s,e): delta[s]+=1, delta[e]-=1
#    Scan sorted keys, compute running sum → find max.
#
# B) Lazy Segment Tree over time range [0..10^9) (O(log N) per call):
#    Range add [s, e-1] by 1.
#    Root stores max overlap = answer.
#    (Uses dynamic/implicit node creation since range is huge.)
#
# Approach A shown here (cleaner); approach B sketch included.
#
# book(10,20): active: {10:+1, 20:-1}  prefix max=1
# book(50,60): active: {10:+1,20:-1,50:+1,60:-1}  max=1
# book(10,40): max=2
# book(5,15):  max=3
# book(5,10):  max=3
# book(25,55): max=3
#
# Time: O(n²) worst case with sorted dict scan
# ============================================================

from sortedcontainers import SortedDict


class MyCalendarThreeDiff:
    """
    Difference array approach with SortedDict.

    >>> mc = MyCalendarThreeDiff()
    >>> mc.book(10,20)
    1
    >>> mc.book(50,60)
    1
    >>> mc.book(10,40)
    2
    >>> mc.book(5,15)
    3
    >>> mc.book(5,10)
    3
    >>> mc.book(25,55)
    3
    """
    def __init__(self):
        self._diff = SortedDict()   # time → delta

    def book(self, start: int, end: int) -> int:
        self._diff[start]  = self._diff.get(start, 0) + 1
        self._diff[end]    = self._diff.get(end,   0) - 1

        running = max_overlap = 0
        for delta in self._diff.values():
            running     += delta
            max_overlap  = max(max_overlap, running)

        return max_overlap


# ----------------------------------------------------------
# Lazy Segment Tree approach (O(log maxT) per call)
# Uses a dict-based implicit tree (no array allocation needed
# since maxT = 10^9 but most nodes will be unused).
# ----------------------------------------------------------
class MyCalendarThreeSegTree:
    """
    Lazy segment tree: range add 1 to [start, end-1].
    Tree root always stores the max overlap (answer).

    >>> mc = MyCalendarThreeSegTree()
    >>> mc.book(10,20)
    1
    >>> mc.book(50,60)
    1
    >>> mc.book(10,40)
    2
    >>> mc.book(5,15)
    3
    """
    def __init__(self):
        self._tree = {}   # node → (max_val, lazy)
        self._MAX  = 10 ** 9

    def _get(self, node):
        return self._tree.get(node, (0, 0))

    def _push_down(self, node):
        val, lz = self._get(node)
        if lz:
            for child in (2*node, 2*node+1):
                cv, cl = self._get(child)
                self._tree[child] = (cv + lz, cl + lz)
            self._tree[node] = (val, 0)

    def _update(self, l, r, ul, ur, node=1):
        if ur < l or r < ul: return
        val, lz = self._get(node)
        if ul <= l and r <= ur:
            self._tree[node] = (val + 1, lz + 1)
            return
        self._push_down(node)
        mid = (l + r) >> 1
        self._update(l,     mid, ul, ur, 2*node)
        self._update(mid+1, r,   ul, ur, 2*node+1)
        lv = self._get(2*node)[0]
        rv = self._get(2*node+1)[0]
        _, lz = self._get(node)
        self._tree[node] = (max(lv, rv), lz)

    def book(self, start: int, end: int) -> int:
        self._update(0, self._MAX, start, end - 1)
        return self._get(1)[0]


if __name__ == "__main__":
    print("=== Diff Array (SortedDict) ===")
    mc = MyCalendarThreeDiff()
    for s, e, exp in [(10,20,1),(50,60,1),(10,40,2),(5,15,3),(5,10,3),(25,55,3)]:
        r = mc.book(s, e)
        print(f"  book({s},{e}) = {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Lazy Segment Tree ===")
    mc2 = MyCalendarThreeSegTree()
    for s, e, exp in [(10,20,1),(50,60,1),(10,40,2),(5,15,3),(5,10,3),(25,55,3)]:
        r = mc2.book(s, e)
        print(f"  book({s},{e}) = {r}  {'✓' if r==exp else '✗'}")
