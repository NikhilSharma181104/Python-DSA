# ============================================================
# Partition Equal Subset Sum  (LeetCode 416 - Medium)
# ============================================================
# Can we split nums into two subsets with equal sum?
# = 0/1 knapsack: can we reach target = total//2?
# See 03_Patterns/03_Knapsack/01_01_knapsack.py
# Time: O(n * target)  Space: O(target)
# ============================================================

from typing import List

def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2: return False
    target = total // 2
    dp     = [False] * (target + 1)
    dp[0]  = True
    for num in nums:
        for s in range(target, num - 1, -1):
            dp[s] = dp[s] or dp[s - num]
    return dp[target]

if __name__ == "__main__":
    for nums, exp in [([1,5,11,5],True),([1,2,3,5],False)]:
        r = can_partition(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")
