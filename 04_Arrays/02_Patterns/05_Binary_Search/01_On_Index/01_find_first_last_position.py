"""
Find First and Last Position of Element in Sorted Array
LeetCode 34: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
Difficulty: Medium

Test Cases:
1. nums=[5,7,7,8,8,10], target=8  -> [3,4]
2. nums=[5,7,7,8,8,10], target=6  -> [-1,-1]
3. nums=[], target=0              -> [-1,-1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan from left for first, from right for last
# ============================================================
def search_range_brute(nums, target):
    first = last = -1
    for i in range(len(nums)):
        if nums[i] == target:
            if first == -1: first = i
            last = i
    return [first, last]

# ============================================================
# BETTER — Binary Search to find target, then expand
# Time: O(n) worst case (all same elements) | Space: O(1)
# Improvement: binary search to find any occurrence, then walk left/right.
# Still O(n) worst case but faster in practice.
# ============================================================
def search_range_expand(nums, target):
    import bisect
    idx = bisect.bisect_left(nums, target)
    if idx == len(nums) or nums[idx] != target:
        return [-1, -1]
    first = idx
    last = idx
    while last + 1 < len(nums) and nums[last + 1] == target:
        last += 1
    return [first, last]

# ============================================================
# OPTIMAL — Two Binary Searches
# Time: O(log n) | Space: O(1)
# Improvement: one binary search for first occurrence (keep going left on match),
# one for last occurrence (keep going right on match). Both O(log n).
# ============================================================
def search_range(nums, target):
    def find(go_left):
        left, right, result = 0, len(nums)-1, -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                result = mid
                if go_left: right = mid - 1   # Keep searching left
                else:       left  = mid + 1   # Keep searching right
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return result

    return [find(True), find(False)]


print(search_range([5,7,7,8,8,10], 8))   # [3,4]
print(search_range([5,7,7,8,8,10], 6))   # [-1,-1]
print(search_range([], 0))               # [-1,-1]
