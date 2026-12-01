# ============================================================
# Longest Increasing Subsequence  (LeetCode 300 - Medium)
# ============================================================
# See 02_Algorithms/01_lis.py for full explanation.
# Patience sort (binary search): O(n log n)
# ============================================================

from bisect import bisect_left
from typing import List

def length_of_lis(nums: List[int]) -> int:
    tails = []
    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)

if __name__ == "__main__":
    for nums, exp in [([10,9,2,5,3,7,101,18],4),([0,1,0,3,2,3],4),([7,7,7],1)]:
        r = length_of_lis(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")
