"""
Problem: Find Minimum in Rotated Sorted Array
Number: LeetCode #153
Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Difficulty: Medium
Companies: Amazon, Microsoft, Google, Facebook
Pattern: Binary Search

Find the minimum element in a rotated sorted array (no duplicates).

Test Cases:
1. [3,4,5,1,2]      -> 1
2. [4,5,6,7,0,1,2]  -> 0
3. [11,13,15,17]    -> 11  (not rotated)
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan — just find the minimum
# ============================================================
def find_min_brute(nums):
    return min(nums)

# ============================================================
# BETTER — Find Rotation Point Linearly
# Time: O(n) | Space: O(1)
# Improvement: scan for the first element smaller than its predecessor.
# That's the rotation point = minimum. Slightly more intentional than min().
# ============================================================
def find_min_linear(nums):
    for i in range(1, len(nums)):
        if nums[i] < nums[i-1]:
            return nums[i]
    return nums[0]   # Not rotated — first element is minimum

# ============================================================
# OPTIMAL — Binary Search
# Time: O(log n) | Space: O(1)
# Improvement: if nums[mid] > nums[right], the minimum is in the right half.
# Otherwise it's at mid or in the left half. Halves search space each step.
# ============================================================
def find_min(nums):
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1    # Min is in right half
        else:
            right = mid       # Min is at mid or in left half

    return nums[left]


print(find_min([3,4,5,1,2]))      # 1
print(find_min([4,5,6,7,0,1,2]))  # 0
print(find_min([11,13,15,17]))    # 11
