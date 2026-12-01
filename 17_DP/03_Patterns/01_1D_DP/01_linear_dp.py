# ============================================================
# Linear DP Problems
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. Climbing Stairs  (LeetCode 70 - Easy)
# ----------------------------------------------------------
# n steps, can climb 1 or 2 at a time. How many ways?
# dp[i] = dp[i-1] + dp[i-2]  (same as Fibonacci)
# ----------------------------------------------------------
def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1


# ----------------------------------------------------------
# 2. House Robber  (LeetCode 198 - Medium)
# ----------------------------------------------------------
# Rob houses — can't rob adjacent houses. Max money.
# dp[i] = max(dp[i-1],  dp[i-2] + nums[i])
#         skip house i   rob house i
# ----------------------------------------------------------
def rob(nums: List[int]) -> int:
    if not nums:      return 0
    if len(nums) == 1: return nums[0]
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
    return prev1


# ----------------------------------------------------------
# 3. House Robber II  (LeetCode 213 - Medium)
# ----------------------------------------------------------
# Houses arranged in a circle — first and last are adjacent.
# Run robber on [0..n-2] and [1..n-1], take the max.
# ----------------------------------------------------------
def rob_circle(nums: List[int]) -> int:
    def rob_line(arr: List[int]) -> int:
        prev2, prev1 = 0, 0
        for n in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + n)
        return prev1

    if len(nums) == 1:
        return nums[0]
    return max(rob_line(nums[:-1]), rob_line(nums[1:]))


# ----------------------------------------------------------
# 4. Decode Ways  (LeetCode 91 - Medium)
# ----------------------------------------------------------
# String of digits — count ways to decode into letters (A=1..Z=26).
# s = "226"  →  3 ways: "BBF", "BZ", "VF"
#
# dp[i] = ways to decode s[:i]
# If s[i-1] != '0':           dp[i] += dp[i-1]  (single digit)
# If 10 <= s[i-2:i] <= 26:    dp[i] += dp[i-2]  (two digits)
# ----------------------------------------------------------
def num_decodings(s: str) -> int:
    n = len(s)
    if not s or s[0] == "0":
        return 0

    dp = [0] * (n + 1)
    dp[0] = 1   # empty string = 1 way
    dp[1] = 1   # first char (non-zero guaranteed above)

    for i in range(2, n + 1):
        one_digit = int(s[i-1])
        two_digit = int(s[i-2:i])

        if one_digit != 0:
            dp[i] += dp[i-1]
        if 10 <= two_digit <= 26:
            dp[i] += dp[i-2]

    return dp[n]


# ----------------------------------------------------------
# 5. Min Cost Climbing Stairs  (LeetCode 746 - Easy)
# ----------------------------------------------------------
# cost[i] = cost to step on stair i. Can start from 0 or 1.
# dp[i] = min cost to reach stair i
# ----------------------------------------------------------
def min_cost_climbing_stairs(cost: List[int]) -> int:
    n     = len(cost)
    prev2, prev1 = cost[0], cost[1]
    for i in range(2, n):
        prev2, prev1 = prev1, cost[i] + min(prev1, prev2)
    return min(prev1, prev2)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Climbing Stairs ===")
    for n, exp in [(2,2),(3,3),(5,8),(10,89)]:
        r = climb_stairs(n)
        print(f"  n={n}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== House Robber ===")
    for nums, exp in [([1,2,3,1],4),([2,7,9,3,1],12)]:
        r = rob(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== House Robber II ===")
    for nums, exp in [([2,3,2],3),([1,2,3,1],4)]:
        r = rob_circle(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Decode Ways ===")
    for s, exp in [("12",2),("226",3),("06",0),("11106",2)]:
        r = num_decodings(s)
        print(f"  '{s}': {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Min Cost Climbing ===")
    for cost, exp in [([10,15,20],15),([1,100,1,1,1,100,1,1,100,1],6)]:
        r = min_cost_climbing_stairs(cost)
        print(f"  {cost}: {r}  {'✓' if r==exp else '✗'}")
