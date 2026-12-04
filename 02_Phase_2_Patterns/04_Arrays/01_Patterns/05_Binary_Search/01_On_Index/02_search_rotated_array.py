"""
Search in Rotated Sorted Array
LeetCode 33: https://leetcode.com/problems/search-in-rotated-sorted-array/
Difficulty: Medium

Test Cases:
1. nums=[4,5,6,7,0,1,2], target=0  -> 4
2. nums=[4,5,6,7,0,1,2], target=3  -> -1
3. nums=[1], target=0              -> -1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan — no need for sorted property
# ============================================================
def search_brute(nums, target):
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1

# ============================================================
# BETTER — Find Pivot + Two Binary Searches
# Time: O(log n) | Space: O(1)
# Improvement: first find the rotation pivot with binary search,
# then binary search in the correct half.
# ============================================================
def search_two_pass(nums, target):
    # Find minimum index (pivot)
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    pivot = left

    # Binary search in the correct half
    def bs(lo, hi):
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target: return mid
            elif nums[mid] < target: lo = mid + 1
            else: hi = mid - 1
        return -1

    n = len(nums)
    result = bs(0, pivot - 1)
    return result if result != -1 else bs(pivot, n - 1)

# ============================================================
# OPTIMAL — Single Binary Search
# Time: O(log n) | Space: O(1)
# Improvement: determine which half is sorted at each step.
# If left half is sorted and target is in its range → go left.
# Otherwise → go right. Single pass, no pivot needed.
# ============================================================
def search(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:             # Left half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:                                   # Right half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


print(search([4,5,6,7,0,1,2], 0))   # 4
print(search([4,5,6,7,0,1,2], 3))   # -1
print(search([1], 0))               # -1
