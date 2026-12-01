"""
Subarray Sum Equals K (Kadane's context — with negatives)
LeetCode 560: https://leetcode.com/problems/subarray-sum-equals-k/
Difficulty: Medium

Count subarrays with sum = k. Array can have negatives.

Test Cases:
1. nums=[1,2,3], k=3  -> 2  ([1,2] and [3])
2. nums=[1,1,1], k=2  -> 2
3. nums=[1,-1,1], k=1 -> 3
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, sum elements, count matches
# ============================================================
def subarray_sum_brute(nums, k):
    count = 0
    n = len(nums)
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += nums[j]
            if curr == k:
                count += 1
    return count

# ============================================================
# BETTER — Prefix Sum Array + Nested Loop
# Time: O(n²) | Space: O(n)
# Improvement: precompute prefix sums. Subarray [i..j] sum = prefix[j+1]-prefix[i].
# Still O(n²) pairs but avoids recomputing sums from scratch.
# ============================================================
def subarray_sum_prefix_array(nums, k):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + nums[i]
    count = 0
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            if prefix[j] - prefix[i] == k:
                count += 1
    return count

# ============================================================
# OPTIMAL — Prefix Sum + HashMap
# Time: O(n) | Space: O(n)
# Improvement: for each prefix[j], we need prefix[i] = prefix[j] - k.
# Store prefix sum frequencies in a map. Single pass — O(n).
# ============================================================
def subarray_sum(nums, k):
    count = 0
    prefix = 0
    seen = {0: 1}

    for num in nums:
        prefix += num
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1

    return count


print(subarray_sum([1,2,3], 3))   # 2
print(subarray_sum([1,1,1], 2))   # 2
print(subarray_sum([1,-1,1], 1))  # 3
