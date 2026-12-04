"""
Problem: Longest Increasing Subsequence
Number: LeetCode #300
Link: https://leetcode.com/problems/longest-increasing-subsequence/
Difficulty: Medium
Companies: Amazon, Microsoft, Google
Pattern: Dynamic Programming / Binary Search

Find the length of the longest strictly increasing subsequence.

Test Cases:
1. [10,9,2,5,3,7,101,18]  -> 4  (e.g. [2,3,7,101])
2. [0,1,0,3,2,3]          -> 4
3. [7,7,7,7,7]            -> 1
"""

# ============================================================
# BRUTE FORCE — Recursion
# Time: O(2^n) | Space: O(n) recursion stack
# Try every subsequence by including or excluding each element
# ============================================================
def lis_brute(arr):
    def helper(idx, prev):
        if idx == len(arr):
            return 0
        # Option 1: skip current element
        skip = helper(idx + 1, prev)
        # Option 2: take current element if it extends the subsequence
        take = 0
        if arr[idx] > prev:
            take = 1 + helper(idx + 1, arr[idx])
        return max(skip, take)
    return helper(0, float('-inf'))

# ============================================================
# BETTER — Dynamic Programming
# Time: O(n²) | Space: O(n)
# Improvement: dp[i] = length of LIS ending at index i.
# For each i, check all j < i where arr[j] < arr[i].
# Eliminates redundant recomputation via memoization.
# ============================================================
def length_of_lis_dp(arr):
    if not arr:
        return 0
    n = len(arr)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

# ============================================================
# OPTIMAL — Binary Search on Tails Array
# Time: O(n log n) | Space: O(n)
# Improvement: maintain tails[] where tails[i] = smallest tail element
# of any LIS of length i+1. Binary search to find insertion position.
# Reduces inner O(n) loop to O(log n) per element.
# ============================================================
def length_of_lis_binary_search(arr):
    tails = []
    for num in arr:
        left, right = 0, len(tails)
        while left < right:
            mid = (left + right) // 2
            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid
        if left == len(tails):
            tails.append(num)
        else:
            tails[left] = num
    return len(tails)


print(length_of_lis_binary_search([10,9,2,5,3,7,101,18]))  # 4
print(length_of_lis_binary_search([0,1,0,3,2,3]))           # 4
print(length_of_lis_binary_search([7,7,7,7,7]))             # 1
