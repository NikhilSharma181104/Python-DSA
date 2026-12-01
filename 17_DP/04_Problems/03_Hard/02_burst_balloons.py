# ============================================================
# Burst Balloons  (LeetCode 312 - Hard)
# ============================================================
# See 03_Patterns/04_Interval_DP/02_burst_balloons.py
# dp[i][j] = max coins bursting all balloons between i and j.
# k = last balloon to burst in (i..j).
# Time: O(n³)  Space: O(n²)
# ============================================================

from typing import List

def max_coins(nums: List[int]) -> int:
    nums = [1] + nums + [1]
    n    = len(nums)
    dp   = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            for k in range(left + 1, right):
                coins = nums[left] * nums[k] * nums[right]
                dp[left][right] = max(dp[left][right],
                                      dp[left][k] + coins + dp[k][right])
    return dp[0][n-1]

if __name__ == "__main__":
    for nums, exp in [([3,1,5,8],167),([1,5],10)]:
        r = max_coins(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")
