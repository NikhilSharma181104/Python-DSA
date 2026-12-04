"""
Subarray Sum Equals K
LeetCode 560 — https://leetcode.com/problems/subarray-sum-equals-k/

Problem:
Kitne subarrays ka sum exactly k hai?

Input: nums = [1,1,1], k = 2
Output: 2 → [1,1] at index 0-1 and 1-2

Input: nums = [1,2,3], k = 3
Output: 2 → [3] and [1,2]
"""

# ============================================
# APPROACH: Prefix Sum + HashMap
# Time: O(n), Space: O(n)
# ============================================

"""
Key Insight:
prefix_sum[i] - prefix_sum[j] = k
→ prefix_sum[j] = prefix_sum[i] - k

Agar prefix_sum[i] - k pehle se seen mein hai,
to ek subarray mila jiska sum = k!

nums = [1, 1, 1], k = 2

prefix_sum = 0 → seen = {0: 1}

i=0: prefix_sum = 1
     need = 1 - 2 = -1 → not in seen
     seen = {0:1, 1:1}

i=1: prefix_sum = 2
     need = 2 - 2 = 0 → 0 in seen! count += seen[0] = 1
     seen = {0:1, 1:1, 2:1}

i=2: prefix_sum = 3
     need = 3 - 2 = 1 → 1 in seen! count += seen[1] = 1
     seen = {0:1, 1:1, 2:1, 3:1}

Total count = 2 ✓
"""

from collections import defaultdict

def subarray_sum(nums, k):
    prefix_count = defaultdict(int)
    prefix_count[0] = 1   # empty subarray ka prefix sum = 0

    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num

        # Agar (prefix_sum - k) pehle dekha hai → subarray mila
        count += prefix_count[prefix_sum - k]

        # Current prefix sum store karo
        prefix_count[prefix_sum] += 1

    return count

# ============================================
# TEST
# ============================================

print("--- Subarray Sum Equals K ---")
tests = [
    ([1, 1, 1], 2, 2),
    ([1, 2, 3], 3, 2),
    ([1], 0, 0),
    ([1, -1, 1], 1, 3),
    ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
]

for nums, k, expected in tests:
    result = subarray_sum(nums, k)
    status = "✓" if result == expected else "✗"
    print(f"{status} nums={nums}, k={k} → {result} (expected:{expected})")
