"""
Move Zeroes
LeetCode 283: https://leetcode.com/problems/move-zeroes/
Difficulty: Easy

Move all zeros to end, maintain relative order of non-zeros. In-place.

Test Cases:
1. nums=[0,1,0,3,12]  -> [1,3,12,0,0]
2. nums=[0]           -> [0]
3. nums=[1,0,0,0,3,0,12]  -> [1,3,12,0,0,0,0]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Bubble each zero to the end one position at a time
# ============================================================
def move_zeroes_brute(nums):
    n = len(nums)
    for i in range(n):
        for j in range(n - 1):
            if nums[j] == 0 and nums[j+1] != 0:
                nums[j], nums[j+1] = nums[j+1], nums[j]

# ============================================================
# BETTER — Extra Space
# Time: O(n) | Space: O(n)
# Improvement: collect non-zeros, then fill rest with zeros
# ============================================================
def move_zeroes_extra(nums):
    non_zeros = [x for x in nums if x != 0]
    for i in range(len(non_zeros)):
        nums[i] = non_zeros[i]
    for i in range(len(non_zeros), len(nums)):
        nums[i] = 0

# ============================================================
# OPTIMAL — Two Pointers (Same Direction)
# Time: O(n) | Space: O(1)
# Improvement: slow pointer tracks the next position for a non-zero.
# Fast pointer scans. When non-zero found, write it at slow, advance both.
# Then fill remaining positions with zeros. Single pass, in-place.
# ============================================================
def move_zeroes(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


nums = [0,1,0,3,12]
move_zeroes(nums)
print(nums)  # [1,3,12,0,0]

nums = [0]
move_zeroes(nums)
print(nums)  # [0]
