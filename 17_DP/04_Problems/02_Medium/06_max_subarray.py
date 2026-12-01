# ============================================================
# Maximum Subarray  (LeetCode 53 - Medium)
# ============================================================
# Kadane's: dp[i] = max subarray sum ending at i
# dp[i] = max(nums[i], dp[i-1] + nums[i])
# See 03_Patterns/01_1D_DP/02_kadane.py
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List

def max_subarray(nums: List[int]) -> int:
    max_here = max_so_far = nums[0]
    for num in nums[1:]:
        max_here   = max(num, max_here + num)
        max_so_far = max(max_so_far, max_here)
    return max_so_far

if __name__ == "__main__":
    for nums, exp in [([-2,1,-3,4,-1,2,1,-5,4],6),([1],1),([5,4,-1,7,8],23)]:
        r = max_subarray(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")
