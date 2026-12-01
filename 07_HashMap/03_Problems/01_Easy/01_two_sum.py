"""
Two Sum
LeetCode 1 — https://leetcode.com/problems/two-sum/

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
"""

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return []

print("--- Two Sum ---")
print(two_sum([2, 7, 11, 15], 9))  # [0,1]
print(two_sum([3, 2, 4], 6))       # [1,2]
print(two_sum([3, 3], 6))          # [0,1]
