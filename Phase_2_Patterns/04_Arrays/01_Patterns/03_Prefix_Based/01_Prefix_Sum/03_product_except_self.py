"""
Product of Array Except Self
LeetCode 238: https://leetcode.com/problems/product-of-array-except-self/
Difficulty: Medium

Return array where output[i] = product of all elements except nums[i].
No division allowed.

Test Cases:
1. nums=[1,2,3,4]       -> [24,12,8,6]
2. nums=[-1,1,0,-3,3]   -> [0,0,9,0,0]
3. nums=[2,3,4,5]       -> [60,40,30,24]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1) extra
# For each index, multiply all other elements
# ============================================================
def product_except_self_brute(nums):
    n = len(nums)
    result = []
    for i in range(n):
        prod = 1
        for j in range(n):
            if j != i:
                prod *= nums[j]
        result.append(prod)
    return result

# ============================================================
# BETTER — Division (not allowed but shown for intuition)
# Time: O(n) | Space: O(1)
# Compute total product, divide by nums[i] at each index.
# Fails when zeros are present and is explicitly disallowed.
# ============================================================

# ============================================================
# BETTER — Two Prefix Arrays
# Time: O(n) | Space: O(n)
# Improvement: left[i] = product of all elements left of i.
#              right[i] = product of all elements right of i.
#              result[i] = left[i] * right[i].
# ============================================================
def product_except_self_two_arrays(nums):
    n = len(nums)
    left  = [1] * n
    right = [1] * n

    for i in range(1, n):
        left[i] = left[i-1] * nums[i-1]
    for i in range(n-2, -1, -1):
        right[i] = right[i+1] * nums[i+1]

    return [left[i] * right[i] for i in range(n)]

# ============================================================
# OPTIMAL — Single Output Array + Running Product
# Time: O(n) | Space: O(1) extra (output array not counted)
# Improvement: reuse the result array for the left pass,
# then multiply in the right product using a single running variable.
# Eliminates the separate right[] array.
# ============================================================
def product_except_self(nums):
    n = len(nums)
    result = [1] * n

    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]

    right = 1
    for i in range(n-1, -1, -1):
        result[i] *= right
        right *= nums[i]

    return result


print(product_except_self([1,2,3,4]))      # [24,12,8,6]
print(product_except_self([-1,1,0,-3,3]))  # [0,0,9,0,0]
print(product_except_self([2,3,4,5]))      # [60,40,30,24]
