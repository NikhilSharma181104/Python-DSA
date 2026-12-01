"""
Longest Consecutive Sequence
LeetCode 128 — https://leetcode.com/problems/longest-consecutive-sequence/

Input: nums = [100,4,200,1,3,2]
Output: 4
"""

def longest_consecutive(nums):
    """HashSet + Smart Start — O(n)"""
    if not nums:
        return 0
    num_set = set(nums)
    max_length = 0
    for num in num_set:
        if num - 1 not in num_set:
            current, length = num, 1
            while current + 1 in num_set:
                current += 1
                length += 1
            max_length = max(max_length, length)
    return max_length

print("--- Longest Consecutive Sequence ---")
print(longest_consecutive([100, 4, 200, 1, 3, 2]))          # 4
print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # 9
