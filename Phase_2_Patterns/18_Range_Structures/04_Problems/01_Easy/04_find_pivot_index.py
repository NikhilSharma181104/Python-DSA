# ============================================================
# Find Pivot Index  (LeetCode 724 - Easy)
# ============================================================
# Find the leftmost index where sum(left) == sum(right).
# Left sum of index 0 = 0. Right sum of last index = 0.
#
# Prefix sum approach:
#   total = sum(nums)
#   left_sum = 0
#   For each i: right_sum = total - left_sum - nums[i]
#   If left_sum == right_sum → found pivot
#   else left_sum += nums[i]
#
# nums = [1, 7, 3, 6, 5, 6]
# total = 28
#   i=0: left=0,  right=28-0-1=27  → no
#   i=1: left=1,  right=28-1-7=20  → no
#   i=2: left=8,  right=28-8-3=17  → no
#   i=3: left=11, right=28-11-6=11 → YES  return 3 ✓
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def pivot_index(nums: List[int]) -> int:
    """
    >>> pivot_index([1,7,3,6,5,6])
    3
    >>> pivot_index([1,2,3])
    -1
    >>> pivot_index([2,1,-1])
    0
    """
    total    = sum(nums)
    left_sum = 0
    for i, v in enumerate(nums):
        if left_sum == total - left_sum - v:
            return i
        left_sum += v
    return -1


if __name__ == "__main__":
    cases = [
        ([1,7,3,6,5,6],  3),
        ([1,2,3],        -1),
        ([2,1,-1],        0),
        ([-1,-1,-1,-1,-1,0],  2),
    ]
    for nums, exp in cases:
        r = pivot_index(nums)
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")
