# ============================================================
# Burst Balloons Style — Interval DP
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. Burst Balloons  (LeetCode 312 - Hard)
# ----------------------------------------------------------
# n balloons with values. Bursting balloon i earns
# nums[i-1] * nums[i] * nums[i+1] coins.
# Find max coins from bursting all balloons.
#
# Key insight: think BACKWARDS — instead of "which to burst first",
# think "which to burst LAST" in range (i, j).
# If k is the last balloon burst in (i..j):
#   coins = nums[i] * nums[k] * nums[j]  ← k's neighbours are i and j (already gone)
#         + dp[i][k] + dp[k][j]
#
# Add virtual balloons 1 at both ends: nums = [1] + nums + [1]
# dp[i][j] = max coins from bursting all balloons strictly between i and j
#
# nums=[3,1,5,8]  →  167
# nums=[1,3,1,5,8,1] with padding
# dp[0][5] = 167
#
# Time: O(n³)  Space: O(n²)
# ----------------------------------------------------------
def max_coins(nums: List[int]) -> int:
    nums = [1] + nums + [1]
    n    = len(nums)
    dp   = [[0] * n for _ in range(n)]

    # Fill by interval length (gap between boundaries)
    for length in range(2, n):                 # length of gap
        for left in range(0, n - length):
            right = left + length
            for k in range(left + 1, right):   # k = last balloon burst
                coins = nums[left] * nums[k] * nums[right]
                dp[left][right] = max(dp[left][right],
                                      dp[left][k] + coins + dp[k][right])

    return dp[0][n-1]


# ----------------------------------------------------------
# 2. Remove Boxes  (LeetCode 546 - Hard)
# ----------------------------------------------------------
# Remove groups of same-coloured boxes to earn k² points.
# dp[i][j][k] = max points from boxes[i..j] with k extra boxes
#               of colour boxes[i] appended to the left.
#
# Time: O(n⁴)  Space: O(n³)
# ----------------------------------------------------------
def remove_boxes(boxes: List[int]) -> int:
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def dp(i: int, j: int, k: int) -> int:
        if i > j:
            return 0
        # Extend k: pull equal boxes on the right of i into the group
        while i < j and boxes[i+1] == boxes[i]:
            i += 1; k += 1
        # Option 1: remove boxes[i] with its k+1 group
        result = (k + 1) ** 2 + dp(i + 1, j, 0)
        # Option 2: find another box with same colour as boxes[i] and merge
        for m in range(i + 1, j + 1):
            if boxes[m] == boxes[i]:
                result = max(result, dp(i + 1, m - 1, 0) + dp(m, j, k + 1))
        return result

    return dp(0, len(boxes) - 1, 0)


# ----------------------------------------------------------
# 3. Strange Printer  (LeetCode 664 - Hard)
# ----------------------------------------------------------
# Printer prints same character in one turn, can overwrite.
# Find min turns to print string s.
#
# dp[i][j] = min turns to print s[i..j]
# Base: dp[i][i] = 1
# If s[i]==s[j]: dp[i][j] = dp[i][j-1]  (extend last char's turn to j)
# Else: dp[i][j] = min(dp[i][k] + dp[k+1][j]) for k in [i, j-1]
# ----------------------------------------------------------
def strange_printer(s: str) -> int:
    n  = len(s)
    dp = [[0] * n for _ in range(n)]

    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = dp[i][j-1]   # free — same char covers j
            else:
                dp[i][j] = float("inf")
                for k in range(i, j):
                    dp[i][j] = min(dp[i][j], dp[i][k] + dp[k+1][j])

    return dp[0][n-1]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Burst Balloons ===")
    for nums, exp in [([3,1,5,8],167),([1,5],10)]:
        r = max_coins(nums)
        print(f"  {nums}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Remove Boxes ===")
    for boxes, exp in [([1,3,2,2,2,3,4,3,1],23),([1,1,1],9)]:
        r = remove_boxes(boxes)
        print(f"  {boxes}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Strange Printer ===")
    for s, exp in [("aaabbb",2),("aba",2),("abcd",4)]:
        r = strange_printer(s)
        print(f"  '{s}': {r}  {'✓' if r==exp else '✗'}")
