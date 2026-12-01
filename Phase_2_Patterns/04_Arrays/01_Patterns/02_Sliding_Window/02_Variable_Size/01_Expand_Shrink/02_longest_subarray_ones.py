"""
Max Consecutive Ones III
LeetCode 1004: https://leetcode.com/problems/max-consecutive-ones-iii/
Difficulty: Medium

Flip at most k zeros. Return max consecutive 1s.

Test Cases:
1. nums=[1,1,1,0,0,0,1,1,1,1,0], k=2  -> 6
2. nums=[0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k=3  -> 10
3. nums=[1,1,1], k=0  -> 3
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, count zeros — if zeros <= k, it's valid
# ============================================================
def longest_ones_brute(nums, k):
    max_len = 0
    n = len(nums)
    for i in range(n):
        zeros = 0
        for j in range(i, n):
            if nums[j] == 0:
                zeros += 1
            if zeros > k:
                break
            max_len = max(max_len, j - i + 1)
    return max_len

# ============================================================
# OPTIMAL — Sliding Window (Expand + Shrink)
# Time: O(n) | Space: O(1)
# Improvement: maintain a window with at most k zeros.
# Expand right always; shrink left only when zeros exceed k.
# Each element visited at most twice (once added, once removed).
# ============================================================
def longest_ones(nums, k):
    left = 0
    zeros = 0
    max_len = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        while zeros > k:            # Too many zeros — shrink from left
            if nums[left] == 0:
                zeros -= 1
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len


print(longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2))                          # 6
print(longest_ones([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3))         # 10
print(longest_ones([1,1,1], 0))                                            # 3
