"""
Remove Duplicates from Sorted Array
LeetCode 26: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty: Easy

Remove duplicates in-place from sorted array. Return new length.

Test Cases:
1. nums=[1,1,2]              -> 2, nums=[1,2,_]
2. nums=[0,0,1,1,1,2,2,3,3,4] -> 5
3. nums=[1]                  -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(n)
# Build a new list with unique elements, copy back
# ============================================================
def remove_duplicates_brute(nums):
    unique = list(dict.fromkeys(nums))   # Preserves order, removes dups
    for i in range(len(unique)):
        nums[i] = unique[i]
    return len(unique)

# ============================================================
# OPTIMAL — Two Pointers (Same Direction)
# Time: O(n) | Space: O(1)
# Improvement: slow pointer marks the position of the last unique element.
# Fast pointer scans ahead. When fast finds a new value, write it at slow+1.
# No extra space needed — works in-place on the sorted array.
# ============================================================
def remove_duplicates(nums):
    slow = 0

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:   # New unique element found
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1


nums = [1,1,2]
k = remove_duplicates(nums)
print(nums[:k])  # [1,2]

nums = [0,0,1,1,1,2,2,3,3,4]
k = remove_duplicates(nums)
print(nums[:k])  # [0,1,2,3,4]
