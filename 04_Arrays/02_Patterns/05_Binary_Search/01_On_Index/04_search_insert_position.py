"""
Search Insert Position
LeetCode 35: https://leetcode.com/problems/search-insert-position/
Difficulty: Easy

Return index of target if found, else the index where it would be inserted.

Test Cases:
1. nums=[1,3,5,6], target=5  -> 2
2. nums=[1,3,5,6], target=2  -> 1
3. nums=[1,3,5,6], target=7  -> 4
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan — find first index where nums[i] >= target
# ============================================================
def search_insert_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] >= target:
            return i
    return len(nums)

# ============================================================
# OPTIMAL — Binary Search
# Time: O(log n) | Space: O(1)
# Improvement: standard binary search. When target not found,
# left pointer naturally lands at the correct insertion position.
# ============================================================
def search_insert(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left   # Insertion point when not found


print(search_insert([1,3,5,6], 5))   # 2
print(search_insert([1,3,5,6], 2))   # 1
print(search_insert([1,3,5,6], 7))   # 4
print(search_insert([1,3,5,6], 0))   # 0
