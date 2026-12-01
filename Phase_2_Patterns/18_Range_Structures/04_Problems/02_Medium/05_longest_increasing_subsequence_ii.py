# ============================================================
# Longest Increasing Subsequence II  (LeetCode 2407 - Hard)
# ============================================================
# Find the length of the longest strictly increasing subsequence
# of nums such that the difference between consecutive elements
# is at most k.
#
# Segment Tree approach:
#   dp[v] = length of longest valid subsequence ending at value v.
#   For each num x: dp[x] = max(dp[x-k .. x-1]) + 1
#   Query segment tree for max in range [x-k, x-1].
#   Update position x with new dp[x].
#
# Why segment tree? We need range-max query + point update → O(log n).
# Values can be up to 10^5 → seg tree of size 10^5.
#
# nums=[4,2,1,4,3,4,5,8,15], k=3:
#   x=4: max[1..3]=0 → dp[4]=1
#   x=2: max[1..1] needs careful coord → dp[2]=1
#   x=1: dp[1]=1
#   x=4: max[1..3]=max(dp[1],dp[2],dp[3])=1 → dp[4]=max(1,2)=2
#   x=3: max[0..2]=max(dp[1],dp[2])=1 → dp[3]=2
#   x=4: max[1..3]=max(dp[1],dp[2],dp[3])=2 → dp[4]=3
#   x=5: max[2..4]=max(dp[2],dp[3],dp[4])=3 → dp[5]=4
#   x=8: max[5..7]=max(dp[5])=4 → dp[8]=5
#   x=15: max[12..14]=0 → dp[15]=1
#   Answer: 5 ✓
#
# Time: O(n log maxVal)  Space: O(maxVal)
# ============================================================

from typing import List


class _MaxSegTree:
    """Max segment tree over [0..maxVal]."""
    def __init__(self, maxVal: int):
        self.n    = maxVal + 1
        self.tree = [0] * (4 * self.n)

    def update(self, i: int, val: int, node=1, l=0, r=-1):
        if r < 0: r = self.n - 1
        if l == r:
            self.tree[node] = max(self.tree[node], val); return
        mid = (l + r) >> 1
        if i <= mid: self.update(i, val, 2*node,   l,     mid)
        else:        self.update(i, val, 2*node+1, mid+1, r)
        self.tree[node] = max(self.tree[2*node], self.tree[2*node+1])

    def query(self, ql: int, qr: int, node=1, l=0, r=-1) -> int:
        if r < 0: r = self.n - 1
        if ql > r or qr < l: return 0
        if ql <= l and r <= qr: return self.tree[node]
        mid = (l + r) >> 1
        return max(self.query(ql, qr, 2*node,   l,     mid),
                   self.query(ql, qr, 2*node+1, mid+1, r))


def length_of_lis(nums: List[int], k: int) -> int:
    """
    >>> length_of_lis([4,2,1,4,3,4,5,8,15], 3)
    5
    >>> length_of_lis([7,4,5,1,8,12,4,7], 5)
    4
    """
    max_val = max(nums)
    seg     = _MaxSegTree(max_val)
    ans     = 0

    for x in nums:
        best   = seg.query(max(0, x - k), x - 1) if x > 0 else 0
        dp_x   = best + 1
        ans    = max(ans, dp_x)
        seg.update(x, dp_x)

    return ans


if __name__ == "__main__":
    cases = [
        ([4,2,1,4,3,4,5,8,15], 3, 5),
        ([7,4,5,1,8,12,4,7],   5, 4),
        ([1,5],                1, 1),
    ]
    for nums, k, exp in cases:
        r = length_of_lis(nums, k)
        print(f"  nums={nums}, k={k} → {r}  {'✓' if r==exp else '✗'}")
