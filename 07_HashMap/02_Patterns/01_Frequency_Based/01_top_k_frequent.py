"""
Top K Frequent Elements
LeetCode 347 — https://leetcode.com/problems/top-k-frequent-elements/

Problem:
Array mein k most frequent elements return karo.

Input: nums = [1,1,1,2,2,3], k = 2
Output: [1, 2]

Input: nums = [1], k = 1
Output: [1]
"""

# ============================================
# APPROACH 1: Counter + most_common()
# Time: O(n log k), Space: O(n)
# ============================================

from collections import Counter

def top_k_frequent_v1(nums, k):
    freq = Counter(nums)
    return [num for num, _ in freq.most_common(k)]

# ============================================
# APPROACH 2: Bucket Sort (O(n) solution)
# Time: O(n), Space: O(n)
# ============================================

"""
Idea:
- Frequency 1 se n tak ho sakti hai
- Bucket[i] = list of elements with frequency i
- Bucket ko reverse mein traverse karo, k elements lo

nums = [1,1,1,2,2,3], k=2
freq = {1:3, 2:2, 3:1}

Buckets (index = frequency):
bucket[1] = [3]
bucket[2] = [2]
bucket[3] = [1]

Reverse traverse: bucket[3]=[1], bucket[2]=[2] → result = [1, 2]
"""

def top_k_frequent_v2(nums, k):
    freq = Counter(nums)
    n = len(nums)

    # Bucket: index = frequency, value = list of elements
    bucket = [[] for _ in range(n + 1)]
    for num, count in freq.items():
        bucket[count].append(num)

    result = []
    for i in range(n, 0, -1):   # high frequency se low frequency
        for num in bucket[i]:
            result.append(num)
            if len(result) == k:
                return result

    return result

# ============================================
# TEST
# ============================================

print("--- Top K Frequent Elements ---")
tests = [
    ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
    ([1], 1, {1}),
    ([1, 2], 2, {1, 2}),
    ([4, 1, -1, 2, -1, 2, 3], 2, {-1, 2}),
]

for nums, k, expected in tests:
    r1 = set(top_k_frequent_v1(nums, k))
    r2 = set(top_k_frequent_v2(nums, k))
    status = "✓" if r1 == expected else "✗"
    print(f"{status} nums={nums}, k={k} → Counter:{r1}, Bucket:{r2}")
