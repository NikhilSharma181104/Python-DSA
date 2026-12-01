# ============================================================
# House Robber  (LeetCode 198 - Medium)
# ============================================================
# Can't rob adjacent houses. Maximise money.
# dp[i] = max(dp[i-1], dp[i-2] + nums[i])
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List

def rob(nums: List[int]) -> int:
    if len(nums) == 1: return nums[0]
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
    return prev1

if __name__ == "__main__":
    for nums, exp in [([1,2,3,1],4),([2,7,9,3,1],12)]:
        r = rob(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")
