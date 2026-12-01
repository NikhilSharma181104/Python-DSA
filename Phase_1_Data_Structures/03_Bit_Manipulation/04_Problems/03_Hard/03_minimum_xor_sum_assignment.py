# ============================================================
# Minimum XOR Sum of Two Arrays  (LeetCode 1879 - Hard)
# ============================================================
# Permute nums2 to minimise sum of (nums1[i] XOR nums2[i]).
#
# Bitmask DP (assignment problem over XOR cost):
#   State: dp[mask] = minimum XOR sum when we have assigned
#          elements of nums2 corresponding to set bits in mask
#          to nums1[0..popcount(mask)-1].
#
#   Transition:
#     For each mask, let i = popcount(mask) - 1  (which nums1 element)
#     For each bit j set in mask (meaning nums2[j] was assigned last):
#       dp[mask] = min(dp[mask ^ (1<<j)] + (nums1[i] ^ nums2[j]))
#
# nums1=[1,2], nums2=[2,3]:
#   dp[00]=0
#   dp[01]: j=0 -> dp[00]+(1^2)=3    -> dp[01]=3
#   dp[10]: j=1 -> dp[00]+(1^3)=2    -> dp[10]=2
#   dp[11]: j=0 -> dp[10]+(2^2)=2    -> 2
#           j=1 -> dp[01]+(2^3)=4    -> min=2
#   Answer: 2 [OK]
#
# Time: O(n * 2^n)  Space: O(2^n)
# ============================================================

from typing import List


def minimum_xor_sum(nums1: List[int], nums2: List[int]) -> int:
    """
    >>> minimum_xor_sum([1,2],[2,3])
    2
    >>> minimum_xor_sum([1,0,3],[0,3,1])
    0
    """
    n   = len(nums1)
    INF = float('inf')
    dp  = [INF] * (1 << n)
    dp[0] = 0

    for mask in range(1, 1 << n):
        i = bin(mask).count('1') - 1   # which nums1 index we are assigning
        for j in range(n):
            if (mask >> j) & 1:        # nums2[j] is in this mask
                prev = mask ^ (1 << j)
                if dp[prev] + (nums1[i] ^ nums2[j]) < dp[mask]:
                    dp[mask] = dp[prev] + (nums1[i] ^ nums2[j])

    return dp[(1 << n) - 1]


if __name__ == "__main__":
    cases = [
        ([1,2],   [2,3],   2),
        ([1,0,3], [0,3,1], 0),
        ([3,2,1], [1,2,3], 0),
    ]
    for nums1, nums2, exp in cases:
        r = minimum_xor_sum(nums1, nums2)
        print(f"  nums1={nums1}, nums2={nums2} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
