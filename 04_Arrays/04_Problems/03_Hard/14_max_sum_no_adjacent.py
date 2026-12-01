"""
Problem: Maximum Sum of Non-Adjacent Elements (House Robber)
Number: LeetCode #198 (Part I) / LeetCode #213 (Part II - Circular)
Link I:  https://leetcode.com/problems/house-robber/
Link II: https://leetcode.com/problems/house-robber-ii/
Difficulty: Medium/Hard
Companies: Amazon, Google, Microsoft, Airbnb, LinkedIn
Pattern: Dynamic Programming

Part I:  Linear array — max sum picking no two adjacent elements.
Part II: Circular array — first and last elements are also adjacent.

Test Cases:
1. [2,7,9,3,1]   -> 12  (2+9+1)
2. [1,2,3,1]     -> 4   (1+3)
3. [2,3,2]       -> 3   circular (can't take both 2s)
"""

# ============================================================
# BRUTE FORCE — Part I
# Time: O(2^n) | Space: O(n) recursion
# Try every subset, skip adjacent pairs, track max sum
# ============================================================
def rob_brute(nums):
    def helper(idx):
        if idx >= len(nums):
            return 0
        # Take current element (skip next) or skip current
        return max(nums[idx] + helper(idx + 2), helper(idx + 1))
    return helper(0)

# ============================================================
# BETTER — DP Array
# Time: O(n) | Space: O(n)
# Improvement: dp[i] = max sum using first i elements.
# dp[i] = max(dp[i-1], dp[i-2] + nums[i-1]).
# Eliminates redundant recursion via bottom-up DP.
# ============================================================
def rob_dp_array(nums):
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    n = len(nums)
    dp = [0] * (n + 1)
    dp[1] = nums[0]
    for i in range(2, n + 1):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i-1])
    return dp[n]

# ============================================================
# OPTIMAL — Part I: Two Variables (Space Optimized DP)
# Time: O(n) | Space: O(1)
# Improvement: dp only needs the previous two values → use two variables.
# ============================================================
def rob_linear(nums):
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    prev2 = prev1 = 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2, prev1 = prev1, curr
    return prev1

# ============================================================
# OPTIMAL — Part II: Circular (Run Linear Twice)
# Time: O(n) | Space: O(1)
# Key insight: in a circular array, either the first or last element
# is excluded. Run rob_linear on nums[:-1] and nums[1:], take the max.
# ============================================================
def rob_circular(nums):
    if len(nums) == 1:
        return nums[0]
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


# Linear
print(rob_linear([2, 7, 9, 3, 1]))   # 12
print(rob_linear([1, 2, 3, 1]))       # 4

# Circular
print(rob_circular([2, 3, 2]))        # 3
print(rob_circular([1, 2, 3, 1]))     # 4
