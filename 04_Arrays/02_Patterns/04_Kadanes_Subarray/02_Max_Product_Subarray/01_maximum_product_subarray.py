"""
Maximum Product Subarray
LeetCode 152: https://leetcode.com/problems/maximum-product-subarray/
Difficulty: Medium

Find contiguous subarray with largest product.

Test Cases:
1. nums=[2,3,-2,4]   -> 6  ([2,3])
2. nums=[-2,0,-1]    -> 0
3. nums=[-2,3,-4]    -> 24
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, compute product, track maximum
# ============================================================
def max_product_brute(nums):
    max_prod = float('-inf')
    n = len(nums)
    for i in range(n):
        curr = 1
        for j in range(i, n):
            curr *= nums[j]
            max_prod = max(max_prod, curr)
    return max_prod

# ============================================================
# BETTER — Prefix / Suffix Products
# Time: O(n) | Space: O(1)
# Improvement: a negative number flips max↔min.
# Scan left-to-right AND right-to-left, tracking running product.
# Reset to 1 when hitting 0. The max of both scans is the answer.
# ============================================================
def max_product_prefix_suffix(nums):
    max_prod = float('-inf')
    prefix = suffix = 1
    n = len(nums)
    for i in range(n):
        prefix *= nums[i]
        suffix *= nums[n - 1 - i]
        max_prod = max(max_prod, prefix, suffix)
        if prefix == 0: prefix = 1
        if suffix == 0: suffix = 1
    return max_prod

# ============================================================
# OPTIMAL — Track Both Max and Min
# Time: O(n) | Space: O(1)
# Improvement: at each step, a negative number can turn the current
# minimum into the new maximum (and vice versa). Track both.
# curr_max = max(num, max*num, min*num)
# curr_min = min(num, max*num, min*num)
# ============================================================
def max_product(nums):
    max_prod = min_prod = result = nums[0]

    for num in nums[1:]:
        candidates = (num, max_prod * num, min_prod * num)
        max_prod = max(candidates)
        min_prod = min(candidates)
        result = max(result, max_prod)

    return result


print(max_product([2,3,-2,4]))    # 6
print(max_product([-2,0,-1]))     # 0
print(max_product([-2,3,-4]))     # 24
