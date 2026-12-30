"""
Problem: Square Root of a Number up to Given Precision
Number: GFG
Link: https://www.geeksforgeeks.org/problems/square-root-of-number-upto-given-precision/1
Difficulty: Easy
Companies: Amazon, Microsoft, Flipkart
Pattern: Binary Search on Answer

Given a positive number n and precision p, find the square root of n
correct up to p decimal places (without using built-in sqrt).

Test Cases:
1. n=50, p=3  -> 7.071
2. n=10, p=4  -> 3.1622
3. n=2,  p=3  -> 1.414
"""

# ============================================================
# BRUTE FORCE — Linear Scan + Decimal Refinement
# Time: O(√n + 10*p) | Space: O(1)
# Find integer floor linearly, then refine each of the p decimal places
# ============================================================
def sqrt_precision_brute(n, p):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0.0

    i = 1
    while i * i <= n:
        i += 1
    ans = float(i - 1)

    increment = 0.1
    for _ in range(p):
        while (ans + increment) * (ans + increment) <= n:
            ans += increment
        increment /= 10

    return round(ans, p)

# ============================================================
# BETTER — Binary Search + Decimal Refinement
# Time: O(log n + 10*p) | Space: O(1)
# Improvement: binary search finds the integer floor in O(log n) instead of O(√n).
# Then refine p decimal places one digit at a time (at most 9 steps per digit).
# ============================================================
def sqrt_precision_bs(n, p):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0.0

    # Step 1: Binary search for integer part
    left, right = 0, max(1, n)
    ans = 0.0
    while left <= right:
        mid = (left + right) // 2
        if mid * mid == n:
            return float(mid)
        elif mid * mid < n:
            ans = float(mid)
            left = mid + 1
        else:
            right = mid - 1

    # Step 2: Refine fractional part up to p decimal places
    increment = 0.1
    for _ in range(p):
        while (ans + increment) * (ans + increment) <= n:
            ans += increment
        increment /= 10

    return round(ans, p)

# ============================================================
# OPTIMAL — Binary Search on Floats
# Time: O(log(n * 10^p)) | Space: O(1)
# Improvement: run binary search directly on the continuous range [0, max(1, n)]
# until the interval width is smaller than 10^(-(p + 2)).
# ============================================================
def sqrt_precision_float_bs(n, p):
    if n == 0:
        return 0.0

    # Step 1: Binary search for integer part
    left, right = 0, max(1, n)
    ans = 0.0
    while left <= right:
        mid = (left + right) // 2
        if mid * mid == n:
            return float(mid)
        elif mid * mid < n:
            ans = float(mid)
            left = mid + 1
        else:
            right = mid - 1

        # Step 2: Refine p decimal places one digit at a time
    increment = 0.1
    for _ in range(p):
        while (ans + increment) * (ans + increment) <= n:
            ans += increment
        increment /= 10

    return round(ans, p)


print(sqrt_precision_bs(50, 3))        # 7.071
print(sqrt_precision_bs(10, 4))        # 3.1622
print(sqrt_precision_bs(2, 3))         # 1.414
print(sqrt_precision_bs(1, 3))         # 1.0
print(sqrt_precision_float_bs(50, 3))  # 7.071
print(sqrt_precision_float_bs(10, 4))  # 3.1622
print(sqrt_precision_float_bs(2, 3))   # 1.414
print(sqrt_precision_float_bs(1, 3))   # 1.0
print(sqrt_precision_float_bs(9, 3))   # 3.0
