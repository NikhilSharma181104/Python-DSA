# ============================================================
# Bitmask DP
# ============================================================
# Use integer bits to represent subsets of items.
# Bit i set (1) = item i is included in the subset.
# Efficient when n ≤ 20 (2^20 = ~1M states).
#
# Key operations:
#   (mask >> i) & 1    → check if bit i is set
#   mask | (1 << i)    → set bit i
#   mask & ~(1 << i)   → clear bit i
#   bin(mask).count('1')→ count set bits
#   (1 << n) - 1       → all-ones mask (full set)
# ============================================================

from typing import List
from functools import lru_cache


# ----------------------------------------------------------
# 1. Travelling Salesman Problem (TSP)
# ----------------------------------------------------------
# Visit all n cities exactly once, return to start. Min cost.
# dp[mask][i] = min cost to visit all cities in mask, ending at i
#
# Time: O(2^n * n²)  Space: O(2^n * n)
# ----------------------------------------------------------
def tsp(dist: List[List[int]]) -> int:
    n    = len(dist)
    INF  = float("inf")
    FULL = (1 << n) - 1

    # dp[mask][i] = min cost to visit cities in mask, currently at i
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0   # start at city 0, mask=0001

    for mask in range(1 << n):
        for u in range(n):
            if dp[mask][u] == INF:
                continue
            if not (mask >> u) & 1:
                continue   # u not in mask — invalid state
            for v in range(n):
                if (mask >> v) & 1:
                    continue   # v already visited
                new_mask     = mask | (1 << v)
                new_cost     = dp[mask][u] + dist[u][v]
                if new_cost < dp[new_mask][v]:
                    dp[new_mask][v] = new_cost

    # Return to start (city 0)
    return min(dp[FULL][i] + dist[i][0] for i in range(1, n)
               if dp[FULL][i] != INF)


# ----------------------------------------------------------
# 2. Assign Work to Workers  (LeetCode 1349 variant)
# ----------------------------------------------------------
# n workers, n tasks. cost[i][j] = cost of worker i doing task j.
# Assign each task to exactly one worker. Minimise total cost.
# dp[mask] = min cost to assign tasks in mask (mask = tasks done)
# ----------------------------------------------------------
def assign_min_cost(cost: List[List[int]]) -> int:
    n    = len(cost)
    dp   = [float("inf")] * (1 << n)
    dp[0] = 0

    for mask in range(1 << n):
        if dp[mask] == float("inf"):
            continue
        worker = bin(mask).count("1")   # next worker to assign
        if worker == n:
            continue
        for task in range(n):
            if not (mask >> task) & 1:
                new_mask      = mask | (1 << task)
                dp[new_mask]  = min(dp[new_mask], dp[mask] + cost[worker][task])

    return dp[(1 << n) - 1]


# ----------------------------------------------------------
# 3. Minimum XOR Sum of Two Arrays  (LeetCode 1879 - Hard)
# ----------------------------------------------------------
# Assign each element of nums2 to exactly one element of nums1.
# Minimise sum of (nums1[i] XOR nums2[j]) for all i.
# dp[mask] = min XOR sum assigning first popcount(mask) elements
#            of nums1 to the elements of nums2 marked by mask
# ----------------------------------------------------------
def minimum_xor_sum(nums1: List[int], nums2: List[int]) -> int:
    n    = len(nums1)
    dp   = [float("inf")] * (1 << n)
    dp[0] = 0

    for mask in range(1 << n):
        if dp[mask] == float("inf"):
            continue
        i = bin(mask).count("1")   # index into nums1
        if i == n:
            continue
        for j in range(n):
            if not (mask >> j) & 1:
                new_mask     = mask | (1 << j)
                dp[new_mask] = min(dp[new_mask],
                                   dp[mask] + (nums1[i] ^ nums2[j]))

    return dp[(1 << n) - 1]


# ----------------------------------------------------------
# 4. Partition to K Equal Sum Subsets  (LeetCode 698 - Medium)
# ----------------------------------------------------------
# Can we partition nums into k subsets with equal sum?
# dp[mask] = sum of current partition bucket when items in mask
#            have been placed.
# ----------------------------------------------------------
def can_partition_k_subsets(nums: List[int], k: int) -> bool:
    total = sum(nums)
    if total % k != 0:
        return False
    target = total // k
    if max(nums) > target:
        return False

    n    = len(nums)
    dp   = [-1] * (1 << n)
    dp[0] = 0   # sum in current bucket = 0

    for mask in range(1 << n):
        if dp[mask] == -1:
            continue
        for i in range(n):
            if (mask >> i) & 1:
                continue   # already used
            if dp[mask] + nums[i] <= target:
                new_mask     = mask | (1 << i)
                dp[new_mask] = (dp[mask] + nums[i]) % target

    return dp[(1 << n) - 1] == 0


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== TSP ===")
    dist = [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]
    r = tsp(dist)
    print(f"  4-city TSP: {r}  {'✓' if r==80 else '✗'}")

    print("\n=== Min Assignment Cost ===")
    cost = [[9,2,7,8],[6,4,3,7],[5,8,1,8],[7,6,9,4]]
    r = assign_min_cost(cost)
    print(f"  min cost: {r}  {'✓' if r==13 else '✗'}")

    print("\n=== Min XOR Sum ===")
    for n1, n2, exp in [([1,2],[2,3],2),([1,0,3],[5,3,2],8)]:
        r = minimum_xor_sum(n1, n2)
        print(f"  {n1} XOR {n2}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Partition K Subsets ===")
    for nums, k, exp in [([4,3,2,3,5,2,1],4,True),([1,2,3,4],3,False)]:
        r = can_partition_k_subsets(nums, k)
        print(f"  {nums}, k={k}: {r}  {'✓' if r==exp else '✗'}")
