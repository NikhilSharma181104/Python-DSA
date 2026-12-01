"""
Contains Duplicate
LeetCode 217 — https://leetcode.com/problems/contains-duplicate/

Input: nums = [1,2,3,1]
Output: True
"""

def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

print("--- Contains Duplicate ---")
print(contains_duplicate([1, 2, 3, 1]))  # True
print(contains_duplicate([1, 2, 3, 4]))  # False
