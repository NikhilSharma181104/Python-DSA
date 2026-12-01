# ============================================================
# Min Cost Climbing Stairs  (LeetCode 746 - Easy)
# ============================================================
# cost[i] = cost to step on stair i. Pay cost, jump 1 or 2 steps.
# Can start from index 0 or 1. Find min cost to reach the top.
# dp[i] = min cost to reach stair i
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List

def min_cost_climbing_stairs(cost: List[int]) -> int:
    prev2, prev1 = cost[0], cost[1]
    for i in range(2, len(cost)):
        prev2, prev1 = prev1, cost[i] + min(prev1, prev2)
    return min(prev1, prev2)

if __name__ == "__main__":
    for cost, exp in [([10,15,20],15),([1,100,1,1,1,100,1,1,100,1],6)]:
        r = min_cost_climbing_stairs(cost)
        print(f"  {cost}: {r}  {'✓' if r==exp else '✗'}")
