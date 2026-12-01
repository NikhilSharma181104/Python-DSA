"""
Problem: Find All Numbers Disappeared in an Array
Number: LeetCode #448
Link: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
Difficulty: Easy
Companies: Amazon, Google, Facebook
Pattern: Index Marking / Cyclic Sort

Array of n integers where each is in [1,n]. Some appear twice, some missing.
Find all missing numbers. O(n) time, O(1) extra space.

Test Cases:
1. [4,3,2,7,8,2,3,1]  -> [5,6]
2. [1,1]               -> [2]
3. [2,2]               -> [1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each number 1..n, do a linear scan to check if it's present
# ============================================================
def find_disappeared_brute(nums):
    n = len(nums)
    result = []
    for i in range(1, n + 1):
        if i not in nums:   # O(n) linear search each time
            result.append(i)
    return result

# ============================================================
# BETTER — HashSet
# Time: O(n) | Space: O(n)
# Improvement: put all numbers in a set for O(1) lookup.
# Then check 1..n against the set. Two passes, but O(n) extra space.
# ============================================================
def find_disappeared_set(nums):
    num_set = set(nums)
    return [i for i in range(1, len(nums) + 1) if i not in num_set]

# ============================================================
# OPTIMAL — Index Marking (Negation)
# Time: O(n) | Space: O(1)
# Improvement: use the array itself as a presence map.
# For each num, negate nums[abs(num)-1] to mark that value as seen.
# Indices still positive after the pass = those numbers are missing.
# No extra space needed.
# ============================================================
def find_disappeared_numbers(nums):
    for num in nums:
        idx = abs(num) - 1
        if nums[idx] > 0:
            nums[idx] = -nums[idx]

    return [i + 1 for i in range(len(nums)) if nums[i] > 0]


print(find_disappeared_numbers([4,3,2,7,8,2,3,1]))  # [5,6]
print(find_disappeared_numbers([1,1]))                # [2]
print(find_disappeared_numbers([2,2]))                # [1]
