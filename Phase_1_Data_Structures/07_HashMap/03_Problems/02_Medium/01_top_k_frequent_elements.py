"""
Top K Frequent Elements
LeetCode 347 — https://leetcode.com/problems/top-k-frequent-elements/

Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
"""

from collections import Counter

def top_k_frequent(nums, k):
    """Bucket Sort — O(n)"""
    freq = Counter(nums)
    n = len(nums)
    bucket = [[] for _ in range(n + 1)]
    for num, count in freq.items():
        bucket[count].append(num)
    result = []
    for i in range(n, 0, -1):
        for num in bucket[i]:
            result.append(num)
            if len(result) == k:
                return result
    return result

print("--- Top K Frequent ---")
print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # [1,2]
print(top_k_frequent([1], 1))                  # [1]
