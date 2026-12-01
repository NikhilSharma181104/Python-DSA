# ============================================================
# Pow(x, n) -- Binary Exponentiation  (LeetCode 50 - Medium)
# ============================================================
# Implement pow(x, n), which calculates x raised to the power n.
#
# Naive approach:
#   Multiply x by itself n times -> O(n) Time Limit Exceeded!
#
# Bitwise / Binary Exponentiation Insight:
#   Every integer n can be written as a sum of powers of 2 (its binary bits):
#     e.g., n = 13 = 8 + 4 + 1 = 1101₂
#     x^13 = x^8 * x^4 * x^1
#
#   By checking the lowest bit of n (n & 1):
#     - If the bit is 1: multiply answer by current power of x.
#     - Square the base at each step: x -> x^2 -> x^4 -> x^8 ...
#     - Shift n right: n >>= 1.
#
# Negative Exponents:
#   x^(-n) = (1 / x)^n
#
# Time Complexity:  O(log n) -- exactly the number of bits in n
# Space Complexity: O(1)
# ============================================================

import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def my_pow(x: float, n: int) -> float:
    """
    Calculate x raised to power n in O(log n) time using binary exponentiation.

    >>> round(my_pow(2.0, 10), 5)
    1024.0
    >>> round(my_pow(2.1, 3), 5)
    9.261
    >>> round(my_pow(2.0, -2), 5)
    0.25
    >>> my_pow(5.0, 0)
    1.0
    """
    if n == 0:
        return 1.0

    # Handle negative powers: x^(-n) = (1/x)^n
    if n < 0:
        x = 1.0 / x
        n = -n

    ans = 1.0
    current_product = x

    while n > 0:
        # If the lowest bit of n is 1, include current_product in answer
        if n & 1:
            ans *= current_product

        # Square the product for the next bit position (x -> x^2 -> x^4 -> x^8)
        current_product *= current_product

        # Shift right to examine the next bit
        n >>= 1

    return ans


if __name__ == "__main__":
    cases = [
        (2.0, 10, 1024.0),
        (2.1, 3, 9.261),
        (2.0, -2, 0.25),
        (3.0, 5, 243.0),
        (1.0, 2147483647, 1.0),
        (-2.0, 3, -8.0),
        (-2.0, 4, 16.0),
        (7.0, 0, 1.0),
    ]

    print("=" * 60)
    print("LeetCode 50 -- Pow(x, n) via Binary Exponentiation")
    print("=" * 60)
    for x, n, exp in cases:
        r = my_pow(x, n)
        status = "[OK]" if abs(r - exp) < 1e-5 else "[FAIL]"
        print(f"  {x}^{n} = {r:.5f} (expected {exp:.5f}) {status}")

