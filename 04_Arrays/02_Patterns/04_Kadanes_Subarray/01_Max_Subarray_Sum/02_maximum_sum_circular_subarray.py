"""
Maximum Sum Circular Subarray
LeetCode 918: https://leetcode.com/problems/maximum-sum-circular-subarray/
Difficulty: Medium

Find max subarray sum in a circular array.

Test Cases:
1. nums=[1,-2,3,-2]  -> 3
2. nums=[5,-3,5]     -> 10  (circular: [5,5])
3. nums=[-3,-2,-3]   -> -2
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every starting index and every length (wrapping around with modulo)
# ============================================================
def max_subarray_circular_brute(nums):
    n = len(nums)
    max_sum = float('-inf')
    for i in range(n):
        curr = 0
        for length in range(1, n + 1):
            curr += nums[(i + length - 1) % n]
            max_sum = max(max_sum, curr)
    return max_sum

# ============================================================
# BETTER — Kadane's on doubled array
# Time: O(n) | Space: O(n)
# Improvement: concatenate array with itself, run Kadane's with window <= n.
# Handles circular wrapping but uses O(n) extra space.
# ============================================================
def max_subarray_circular_doubled(nums):
    n = len(nums)
    doubled = nums + nums
    max_sum = curr = doubled[0]
    start = 0

    for i in range(1, 2 * n):
        if i - start >= n:          # Window exceeds n — shrink
            curr -= doubled[start]
            start += 1
        curr = max(doubled[i], curr + doubled[i])
        max_sum = max(max_sum, curr)
    return max_sum

# ============================================================
# OPTIMAL — Kadane's for max + Kadane's for min
# Time: O(n) | Space: O(1)
# Key insight: circular max subarray is either
#   Case 1: non-circular → standard Kadane's max
#   Case 2: circular → total_sum - min_subarray_sum
#           (the circular part = everything except the minimum middle part)
# If all elements are negative, Case 2 gives empty array → use Case 1.
# ============================================================
def max_subarray_circular(nums):
    total = sum(nums)

    # Kadane's for max subarray
    max_sum = curr_max = nums[0]
    for num in nums[1:]:
        curr_max = max(num, curr_max + num)
        max_sum = max(max_sum, curr_max)

    # Kadane's for min subarray
    min_sum = curr_min = nums[0]
    for num in nums[1:]:
        curr_min = min(num, curr_min + num)
        min_sum = min(min_sum, curr_min)

    # If all negative, circular case = empty → return max_sum
    if total == min_sum:
        return max_sum

    return max(max_sum, total - min_sum)


print(max_subarray_circular([1,-2,3,-2]))  # 3
print(max_subarray_circular([5,-3,5]))     # 10
print(max_subarray_circular([-3,-2,-3]))   # -2
