"""
Problem: First Missing Positive
Number: LeetCode #41
Link: https://leetcode.com/problems/first-missing-positive/
Difficulty: Hard
Companies: Amazon, Microsoft, Google, Facebook
Pattern: Cyclic Sort

Find the smallest missing positive integer. Must be O(n) time and O(1) space.

Test Cases:
1. [3,4,-1,1]   -> 2
2. [1,2,0]      -> 3
3. [7,8,9,11]   -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Check 1, 2, 3, ... until one is not found in the array
# ============================================================
def first_missing_positive_brute(nums):
    i = 1
    while True:
        if i not in nums:   # O(n) linear search each time
            return i
        i += 1

# ============================================================
# BETTER — HashSet
# Time: O(n) | Space: O(n)
# Improvement: put all numbers in a set for O(1) lookup.
# Then check 1, 2, 3, ... until one is missing.
# ============================================================
def first_missing_positive_set(nums):
    num_set = set(nums)
    i = 1
    while i in num_set:
        i += 1
    return i

# ============================================================
# OPTIMAL — Cyclic Sort
# Time: O(n) | Space: O(1)
# Improvement: place each number in [1,n] at index = number - 1.
# Then scan for first index where nums[i] != i+1.
# Uses the array itself as a hash map — no extra space.
# ============================================================
def first_missing_positive(nums):
    n = len(nums)
    i = 0

    while i < n:
        correct = nums[i] - 1
        if 1 <= nums[i] <= n and nums[i] != nums[correct]:
            nums[i], nums[correct] = nums[correct], nums[i]
        else:
            i += 1

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    return n + 1


print(first_missing_positive([3,4,-1,1]))   # 2
print(first_missing_positive([1,2,0]))       # 3
print(first_missing_positive([7,8,9,11]))    # 1
