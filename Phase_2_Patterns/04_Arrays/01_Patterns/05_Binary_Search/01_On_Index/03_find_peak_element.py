"""
Find Peak Element
LeetCode 162: https://leetcode.com/problems/find-peak-element/
Difficulty: Medium

Find index of a peak element (greater than its neighbors).

Test Cases:
1. nums=[1,2,3,1]        -> 2
2. nums=[1,2,1,3,5,6,4]  -> 5
3. nums=[1]              -> 0
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan — check if each element is greater than both neighbors
# ============================================================
def find_peak_brute(nums):
    n = len(nums)
    for i in range(n):
        left_ok  = (i == 0 or nums[i] > nums[i-1])
        right_ok = (i == n-1 or nums[i] > nums[i+1])
        if left_ok and right_ok:
            return i
    return -1

# ============================================================
# OPTIMAL — Binary Search
# Time: O(log n) | Space: O(1)
# Improvement: if nums[mid] < nums[mid+1], the right side is rising →
# a peak must exist to the right (or at mid+1). Otherwise peak is at
# mid or to the left. Halve the search space each step.
# ============================================================
def find_peak_element(nums):
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[mid+1]:
            left = mid + 1      # Peak is to the right
        else:
            right = mid         # Peak is at mid or to the left

    return left


print(find_peak_element([1,2,3,1]))          # 2
print(find_peak_element([1,2,1,3,5,6,4]))    # 5
print(find_peak_element([1]))                # 0
