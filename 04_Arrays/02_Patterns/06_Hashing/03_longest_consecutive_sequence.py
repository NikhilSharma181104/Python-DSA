"""
Longest Consecutive Sequence
LeetCode 128: https://leetcode.com/problems/longest-consecutive-sequence/
Difficulty: Medium

Find the length of the longest consecutive elements sequence. Must be O(n).

Test Cases:
1. [100,4,200,1,3,2]        -> 4  ([1,2,3,4])
2. [0,3,7,2,5,8,4,6,0,1]   -> 9
3. [1]                      -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n³) | Space: O(1)
# For each number, check if num+1, num+2, ... exist (O(n) each)
# ============================================================
def longest_consecutive_brute(nums):
    max_len = 0
    for num in nums:
        length = 1
        while (num + length) in nums:   # O(n) linear search each time
            length += 1
        max_len = max(max_len, length)
    return max_len

# ============================================================
# BETTER — Sort
# Time: O(n log n) | Space: O(1)
# Improvement: sort the array, then scan for consecutive runs.
# Skip duplicates. Simple but O(n log n) due to sort.
# ============================================================
def longest_consecutive_sort(nums):
    if not nums:
        return 0
    nums.sort()
    max_len = curr = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1]:
            continue                    # Skip duplicate
        elif nums[i] == nums[i-1] + 1:
            curr += 1
            max_len = max(max_len, curr)
        else:
            curr = 1
    return max_len

# ============================================================
# OPTIMAL — HashSet
# Time: O(n) | Space: O(n)
# Improvement: put all numbers in a set for O(1) lookup.
# Only start counting from sequence beginnings (num where num-1 not in set).
# Each number is visited at most twice total → O(n).
# ============================================================
def longest_consecutive(nums):
    if not nums:
        return 0

    num_set = set(nums)
    max_len = 0

    for num in num_set:
        if num - 1 not in num_set:      # Start of a new sequence
            current = num
            length = 1
            while current + 1 in num_set:
                current += 1
                length += 1
            max_len = max(max_len, length)

    return max_len


print(longest_consecutive([100,4,200,1,3,2]))          # 4
print(longest_consecutive([0,3,7,2,5,8,4,6,0,1]))      # 9
print(longest_consecutive([1]))                         # 1
