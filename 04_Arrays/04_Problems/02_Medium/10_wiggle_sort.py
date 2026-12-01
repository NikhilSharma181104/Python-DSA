"""
Problem: Wiggle Sort
Number: LeetCode #280
Link: https://leetcode.com/problems/wiggle-sort/
Difficulty: Medium
Companies: Google, Amazon
Pattern: Greedy

Reorder array in-place so nums[0] <= nums[1] >= nums[2] <= nums[3]...

Test Cases:
1. [3,5,2,1,6,4]  -> valid wiggle (e.g. [3,5,1,6,2,4])
2. [1,1,1,1]      -> valid wiggle ([1,1,1,1])
3. [6,5,4,3,2,1]  -> valid wiggle (e.g. [5,6,3,4,1,2])
"""

# ============================================================
# BRUTE FORCE — Sort then Interleave
# Time: O(n log n) | Space: O(n)
# Sort the array, then interleave smaller and larger halves
# ============================================================
def wiggle_sort_brute(nums):
    sorted_nums = sorted(nums)
    n = len(nums)
    mid = (n + 1) // 2
    result = [0] * n
    result[::2]  = sorted_nums[:mid]    # Even indices: smaller half
    result[1::2] = sorted_nums[mid:]    # Odd indices: larger half
    return result

# ============================================================
# OPTIMAL — Greedy Single Pass
# Time: O(n) | Space: O(1)
# Improvement: scan adjacent pairs. At even index: swap if nums[i] > nums[i+1].
# At odd index: swap if nums[i] < nums[i+1].
# One local swap is always sufficient to fix a violation — no sort needed.
# ============================================================
def wiggle_sort(nums):
    for i in range(len(nums) - 1):
        if (i % 2 == 0 and nums[i] > nums[i+1]) or \
           (i % 2 == 1 and nums[i] < nums[i+1]):
            nums[i], nums[i+1] = nums[i+1], nums[i]
    return nums


def is_wiggle(nums):
    """Verify wiggle property. Time: O(n) | Space: O(1)"""
    for i in range(len(nums) - 1):
        if i % 2 == 0 and nums[i] > nums[i+1]: return False
        if i % 2 == 1 and nums[i] < nums[i+1]: return False
    return True


a = [3,5,2,1,6,4]; print(wiggle_sort(a), is_wiggle(a))   # True
b = [1,1,1,1];     print(wiggle_sort(b), is_wiggle(b))   # True
c = [6,5,4,3,2,1]; print(wiggle_sort(c), is_wiggle(c))   # True
