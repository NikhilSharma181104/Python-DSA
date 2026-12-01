"""
Sort Colors (Dutch National Flag)
LeetCode 75: https://leetcode.com/problems/sort-colors/
Difficulty: Medium

Sort array containing only 0, 1, 2 in-place in one pass.

Test Cases:
1. nums=[2,0,2,1,1,0]  -> [0,0,1,1,2,2]
2. nums=[2,0,1]        -> [0,1,2]
3. nums=[0]            -> [0]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n log n) | Space: O(1)
# Just sort the array — works but ignores the constraint of 3 values
# ============================================================
def sort_colors_brute(nums):
    nums.sort()

# ============================================================
# BETTER — Count Sort (Two Pass)
# Time: O(n) | Space: O(1)
# Improvement: count 0s, 1s, 2s in first pass, overwrite in second pass
# ============================================================
def sort_colors_count(nums):
    count = [0, 0, 0]
    for num in nums:
        count[num] += 1
    idx = 0
    for val in range(3):
        for _ in range(count[val]):
            nums[idx] = val
            idx += 1

# ============================================================
# OPTIMAL — Dutch National Flag (One Pass, Three Pointers)
# Time: O(n) | Space: O(1)
# Improvement: single pass using three pointers.
# low: boundary of 0s, mid: current element, high: boundary of 2s.
# 0 → swap with low, advance both. 1 → advance mid. 2 → swap with high, retreat high.
# ============================================================
def sort_colors(nums):
    low, mid, high = 0, 0, len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1; mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1   # Don't advance mid — swapped element is unchecked


nums = [2,0,2,1,1,0]
sort_colors(nums)
print(nums)  # [0,0,1,1,2,2]

nums = [2,0,1]
sort_colors(nums)
print(nums)  # [0,1,2]
