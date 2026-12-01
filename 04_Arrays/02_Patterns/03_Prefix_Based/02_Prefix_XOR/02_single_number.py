"""
Single Number
LeetCode 136: https://leetcode.com/problems/single-number/
Difficulty: Easy

Every element appears twice except one. Find it.

Test Cases:
1. nums=[4,1,2,1,2]  -> 4
2. nums=[2,2,1]      -> 1
3. nums=[1]          -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each element, count its occurrences — return the one with count 1
# ============================================================
def single_number_brute(nums):
    for num in nums:
        if nums.count(num) == 1:
            return num

# ============================================================
# BETTER — HashMap / Sorting
# Time: O(n) | Space: O(n)
# Improvement: count frequencies in a hash map, return key with count 1.
# ============================================================
def single_number_hash(nums):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    for num, cnt in freq.items():
        if cnt == 1:
            return num

# ============================================================
# OPTIMAL — XOR
# Time: O(n) | Space: O(1)
# Improvement: a ^ a = 0 and a ^ 0 = a.
# XOR all elements — every duplicate cancels out, leaving the unique one.
# No extra space needed at all.
# ============================================================
def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result


print(single_number([4,1,2,1,2]))   # 4
print(single_number([2,2,1]))       # 1
print(single_number([1]))           # 1
