"""
Two Sum
LeetCode 1: https://leetcode.com/problems/two-sum/
Difficulty: Easy

Find two indices such that nums[i] + nums[j] = target.

Test Cases:
1. nums=[2,7,11,15], target=9  -> [0,1]
2. nums=[3,2,4],     target=6  -> [1,2]
3. nums=[3,3],       target=6  -> [0,1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every pair of indices
# ============================================================
def two_sum_brute(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

# ============================================================
# BETTER — Sort + Two Pointers (loses original indices)
# Time: O(n log n) | Space: O(n)
# Improvement: sort with original indices, use two pointers.
# Works but requires storing original indices — not ideal here.
# ============================================================
def two_sum_sort(nums, target):
    indexed = sorted(enumerate(nums), key=lambda x: x[1])
    left, right = 0, len(indexed) - 1
    while left < right:
        s = indexed[left][1] + indexed[right][1]
        if s == target:
            return sorted([indexed[left][0], indexed[right][0]])
        elif s < target:
            left += 1
        else:
            right -= 1
    return []

# ============================================================
# OPTIMAL — HashMap
# Time: O(n) | Space: O(n)
# Improvement: for each element, check if its complement (target - num)
# was already seen. Store index in map. Single pass.
# ============================================================
def two_sum(nums, target):
    seen = {}   # value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []


print(two_sum([2,7,11,15], 9))   # [0,1]
print(two_sum([3,2,4], 6))       # [1,2]
print(two_sum([3,3], 6))         # [0,1]
