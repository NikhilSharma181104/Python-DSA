# ============================================================
# Subset Sum / Target Sum Variants
# ============================================================
# Boolean 0/1 knapsack — can we reach exactly a target?
# ============================================================

from typing import List


# ----------------------------------------------------------
# Classic Subset Sum
# ----------------------------------------------------------
def subset_sum(nums: List[int], target: int) -> bool:
    dp    = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):   # backwards
            dp[s] = dp[s] or dp[s - num]
    return dp[target]


# ----------------------------------------------------------
# LeetCode 494: Target Sum  (Medium)
# ----------------------------------------------------------
# Assign + or - to each number, count ways to reach target.
#
# Maths insight:
#   Let P = sum of positives, N = sum of negatives
#   P - N = target  and  P + N = total
#   → P = (target + total) / 2
#   Count subsets summing to P (same as subset sum count).
# ----------------------------------------------------------
def find_target_sum_ways(nums: List[int], target: int) -> int:
    total = sum(nums)
    # (target + total) must be even and non-negative
    if (total + target) % 2 != 0 or abs(target) > total:
        return 0
    s = (total + target) // 2

    dp    = [0] * (s + 1)
    dp[0] = 1
    for num in nums:
        for j in range(s, num - 1, -1):
            dp[j] += dp[j - num]
    return dp[s]


# ----------------------------------------------------------
# LeetCode 1049: Last Stone Weight II  (Medium)
# ----------------------------------------------------------
# Smash stones — remaining weight is |s1 - s2| where s1,s2
# are sum of two groups. Minimise |s1 - s2|.
# = Partition array into two groups, minimise difference.
# = Find largest subset sum <= total//2 (pack one group as close to half as possible)
# ----------------------------------------------------------
def last_stone_weight_II(stones: List[int]) -> int:
    total  = sum(stones)
    target = total // 2

    dp    = [False] * (target + 1)
    dp[0] = True
    for stone in stones:
        for s in range(target, stone - 1, -1):
            dp[s] = dp[s] or dp[s - stone]

    # Find largest reachable sum <= target
    for s in range(target, -1, -1):
        if dp[s]:
            return total - 2 * s   # |group1 - group2| = total - 2*s
    return total


# ----------------------------------------------------------
# Count of Subsets with Given Sum
# ----------------------------------------------------------
def count_subsets(nums: List[int], target: int) -> int:
    dp    = [0] * (target + 1)
    dp[0] = 1
    for num in nums:
        for s in range(target, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[target]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Subset Sum ===")
    for nums, t, exp in [([3,34,4,12,5,2],9,True),([3,34,4,12,5,2],30,False)]:
        r = subset_sum(nums, t)
        print(f"  {nums}, target={t}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Target Sum ===")
    for nums, t, exp in [([1,1,1,1,1],3,5),([1],1,1),([1],2,0)]:
        r = find_target_sum_ways(nums, t)
        print(f"  {nums}, target={t}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Last Stone Weight II ===")
    for stones, exp in [([2,7,4,1,8,1],1),([31,26,33,21,40],5)]:
        r = last_stone_weight_II(stones)
        print(f"  {stones}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Count Subsets ===")
    for nums, t, exp in [([1,1,2,3],4,3),([1,2,3,4,5],5,3)]:
        r = count_subsets(nums, t)
        print(f"  {nums}, target={t}: {r}  {'✓' if r==exp else '✗'}")
