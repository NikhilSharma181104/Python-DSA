# ============================================================
# 0/1 Knapsack — Each item used at most once
# ============================================================
# dp[w] = max value achievable with capacity w
# Inner loop BACKWARDS to prevent using same item twice.
# ============================================================

from typing import List


# ----------------------------------------------------------
# Classic 0/1 Knapsack
# ----------------------------------------------------------
def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Example:
      weights=[1,3,4], values=[1,4,5], capacity=4
      After item(1,1): dp=[0,1,1,1,1]
      After item(3,4): dp=[0,1,1,4,5]
      After item(4,5): dp=[0,1,1,4,5]  ← 5 wins
    """
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for cap in range(capacity, w - 1, -1):   # backwards
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


def knapsack_01_2d(weights: List[int], values: List[int], capacity: int) -> int:
    """2D version — easier to understand the recurrence."""
    n  = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]                              # skip
            if cap >= weights[i-1]:
                dp[i][cap] = max(dp[i][cap],
                                 dp[i-1][cap - weights[i-1]] + values[i-1])  # take
    return dp[n][capacity]


# ----------------------------------------------------------
# LeetCode 416: Partition Equal Subset Sum  (Medium)
# ----------------------------------------------------------
# Can we partition nums into two subsets with equal sum?
# = Can we find a subset summing to total//2?
# If total is odd → False immediately.
# ----------------------------------------------------------
def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for s in range(target, num - 1, -1):   # backwards
            dp[s] = dp[s] or dp[s - num]

    return dp[target]


# ----------------------------------------------------------
# LeetCode 474: Ones and Zeroes  (Medium)
# ----------------------------------------------------------
# Given strs of 0s/1s and limits m (zeros) and n (ones),
# find largest subset where total 0s <= m and total 1s <= n.
# 2D 0/1 knapsack: dp[i][j] = max items using i zeros and j ones.
# ----------------------------------------------------------
def find_max_form(strs: List[str], m: int, n: int) -> int:
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for s in strs:
        zeros = s.count("0")
        ones  = s.count("1")
        for i in range(m, zeros - 1, -1):
            for j in range(n, ones - 1, -1):
                dp[i][j] = max(dp[i][j], dp[i - zeros][j - ones] + 1)
    return dp[m][n]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== 0/1 Knapsack ===")
    w, v, cap = [1,3,4], [1,4,5], 4
    r1 = knapsack_01(w, v, cap)
    r2 = knapsack_01_2d(w, v, cap)
    print(f"  1D={r1}, 2D={r2}  {'✓' if r1==r2==5 else '✗'}")

    print("\n=== Partition Equal Subset Sum ===")
    for nums, exp in [([1,5,11,5],True),([1,2,3,5],False)]:
        r = can_partition(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Ones and Zeroes ===")
    r = find_max_form(["10","0001","111001","1","0"], 5, 3)
    print(f"  m=5,n=3: {r}  {'✓' if r==4 else '✗'}")
