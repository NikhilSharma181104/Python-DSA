"""
Subarray Sum Equals K
LeetCode 560 — https://leetcode.com/problems/subarray-sum-equals-k/

Input: nums = [1,1,1], k = 2
Output: 2
"""

from collections import defaultdict

def subarray_sum(nums, k):
    """Prefix Sum + HashMap — O(n)"""
    prefix_count = defaultdict(int)
    prefix_count[0] = 1
    prefix_sum = 0
    count = 0
    for num in nums:
        prefix_sum += num
        count += prefix_count[prefix_sum - k]
        prefix_count[prefix_sum] += 1
    return count

print("--- Subarray Sum Equals K ---")
print(subarray_sum([1, 1, 1], 2))      # 2
print(subarray_sum([1, 2, 3], 3))      # 2
print(subarray_sum([1, -1, 1], 1))     # 3
