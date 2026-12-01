"""
Problem: Count of Range Sum
Number: LeetCode #327
Link: https://leetcode.com/problems/count-of-range-sum/
Difficulty: Hard
Companies: Google, Amazon
Pattern: Prefix Sum + Merge Sort

Count the number of range sums that lie in [lower, upper].
Range sum S(i,j) = nums[i] + ... + nums[j].

Test Cases:
1. nums=[-2,5,-1], lower=-2, upper=2  -> 3
2. nums=[0], lower=0, upper=0         -> 1
3. nums=[1,-1], lower=0, upper=0      -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, compute sum, check if in [lower, upper]
# ============================================================
def count_range_sum_brute(nums, lower, upper):
    count = 0
    n = len(nums)
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += nums[j]
            if lower <= curr <= upper:
                count += 1
    return count

# ============================================================
# BETTER — Prefix Sum + Nested Loop
# Time: O(n²) | Space: O(n)
# Improvement: precompute prefix sums. Range sum [i..j] = prefix[j+1]-prefix[i].
# Still O(n²) pairs but avoids recomputing sums from scratch.
# Sets up the insight for the optimal solution.
# ============================================================
def count_range_sum_prefix(nums, lower, upper):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + nums[i]

    count = 0
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            s = prefix[j] - prefix[i]
            if lower <= s <= upper:
                count += 1
    return count

# ============================================================
# OPTIMAL — Prefix Sum + Merge Sort
# Time: O(n log n) | Space: O(n)
# Improvement: during merge sort of prefix sums, count valid pairs
# (i from left half, j from right half) where lower <= prefix[j]-prefix[i] <= upper.
# Two pointers on the right half per left element → O(n) counting per merge level.
# ============================================================
def count_range_sum(nums, lower, upper):
    prefix = [0] * (len(nums) + 1)
    for i, num in enumerate(nums):
        prefix[i+1] = prefix[i] + num

    def merge_count(arr):
        if len(arr) <= 1:
            return 0

        mid = len(arr) // 2
        left, right = arr[:mid], arr[mid:]
        count = merge_count(left) + merge_count(right)

        # Count valid pairs: lower <= right[j] - left[i] <= upper
        j = k = 0
        for val in left:
            while j < len(right) and right[j] - val < lower:
                j += 1
            while k < len(right) and right[k] - val <= upper:
                k += 1
            count += k - j

        arr[:] = sorted(left + right)   # Merge step
        return count

    return merge_count(prefix)


print(count_range_sum([-2, 5, -1], -2, 2))  # 3
print(count_range_sum([0], 0, 0))            # 1
print(count_range_sum([1, -1], 0, 0))        # 1
