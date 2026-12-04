"""
Problem: Sqrt(x)
Number: LeetCode #69
Link: https://leetcode.com/problems/sqrtx/
Difficulty: Easy
Companies: Amazon, Google, Facebook, Apple
Pattern: Binary Search on Answer

Compute the integer square root of x (floor value). No built-ins allowed.

Test Cases:
1. x=4   -> 2
2. x=8   -> 2  (floor of 2.828...)
3. x=25  -> 5
"""

# ============================================================
# BRUTE FORCE
# Time: O(√x) | Space: O(1)
# Try every integer from 1 upward until i² > x
# ============================================================
def sqrt_brute(x):
    if x < 2:
        return x
    i = 1
    while i * i <= x:
        i += 1
    return i - 1

# ============================================================
# BETTER — Binary Search
# Time: O(log x) | Space: O(1)
# Improvement: search space [1, x//2] is monotonic — if i²<=x then (i-1)²<=x.
# Binary search finds the floor sqrt in O(log x) instead of O(√x).
# ============================================================
def sqrt_bs(x):
    if x < 2:
        return x
    left, right, result = 1, x // 2, 0
    while left <= right:
        mid = (left + right) // 2
        if mid * mid == x:
            return mid
        elif mid * mid < x:
            result = mid        # Best floor candidate so far
            left = mid + 1
        else:
            right = mid - 1
    return result

# ============================================================
# OPTIMAL — Newton's Method
# Time: O(log x) | Space: O(1)
# Improvement: Newton's method converges quadratically (much faster than
# binary search in practice). r = (r + x//r) // 2 until r² <= x.
# Fewer iterations than binary search for large x.
# ============================================================
def sqrt_newton(x):
    if x < 2:
        return x
    r = x
    while r * r > x:
        r = (r + x // r) // 2
    return r


print(sqrt_bs(4))    # 2
print(sqrt_bs(8))    # 2
print(sqrt_bs(25))   # 5
print(sqrt_newton(8))   # 2
print(sqrt_newton(25))  # 5
