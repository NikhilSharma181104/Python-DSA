"""
Maximum Subarray (Kadane's Algorithm)
LeetCode 53: https://leetcode.com/problems/maximum-subarray/
Difficulty: Medium

Find contiguous subarray with largest sum.

Test Cases:
1. nums=[-2,1,-3,4,-1,2,1,-5,4]  -> 6  ([4,-1,2,1])
2. nums=[1]                        -> 1
3. nums=[5,4,-1,7,8]              -> 23
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, track maximum sum
# ============================================================
def max_subarray_brute(nums):
    max_sum = float('-inf')
    n = len(nums)
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += nums[j]
            max_sum = max(max_sum, curr)
    return max_sum

# ============================================================
# BETTER — Prefix Sum
# Time: O(n) | Space: O(n)
# Improvement: max subarray sum ending at j = prefix[j+1] - min(prefix[0..j]).
# Track running minimum prefix sum as we go.
# ============================================================
def max_subarray_prefix(nums):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + nums[i]

    max_sum = float('-inf')
    min_prefix = 0
    for i in range(1, n + 1):
        max_sum = max(max_sum, prefix[i] - min_prefix)
        min_prefix = min(min_prefix, prefix[i])
    return max_sum

# ============================================================
# OPTIMAL — Kadane's Algorithm
# Time: O(n) | Space: O(1)
# Improvement: at each element, decide: extend current subarray or start fresh.
# curr_sum = max(num, curr_sum + num). Track global max.
# Single pass, no extra space.
# ============================================================
def max_subarray(nums):
    max_sum = curr_sum = nums[0]

    for num in nums[1:]:
        curr_sum = max(num, curr_sum + num)   # Start fresh or extend
        max_sum = max(max_sum, curr_sum)

    return max_sum


print(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))  # 6
print(max_subarray([1]))                        # 1
print(max_subarray([5,4,-1,7,8]))              # 23
