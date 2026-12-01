# ============================================================
# Divide Two Integers  (LeetCode 29 - Medium)
# ============================================================
# Given two integers dividend and divisor, divide two integers
# WITHOUT using multiplication, division, and mod operator.
#
# Return the quotient after dividing dividend by divisor.
# Integer division should truncate toward zero.
#
# Bitwise Insight:
#   Subtracting divisor one by one is O(N) -> Time Limit Exceeded!
#   Instead, we can subtract the largest multiple of divisor using
#   bit shifts: (divisor << k) = divisor * 2^k.
#
#   We start with k = 31 and decrement to 0:
#     If (divisor << k) <= dividend:
#       dividend -= (divisor << k)
#       quotient += (1 << k)
#
# Time Complexity:  O(31) = O(1)
# Space Complexity: O(1)
# ============================================================

import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def divide(dividend: int, divisor: int) -> int:
    """
    Divide two integers without *, /, or %. Truncates toward zero.

    >>> divide(10, 3)
    3
    >>> divide(7, -3)
    -2
    >>> divide(0, 1)
    0
    >>> divide(-1, 1)
    -1
    """
    # 32-bit signed integer limits
    INT_MAX = 2**31 - 1   #  2147483647
    INT_MIN = -2**31      # -2147483648

    # Corner case: overflow when dividing INT_MIN by -1
    if dividend == INT_MIN and divisor == -1:
        return INT_MAX

    # Determine sign of result using XOR
    # Result is negative if signs differ: (dividend < 0) ^ (divisor < 0)
    negative = (dividend < 0) ^ (divisor < 0)

    # Work with absolute values
    a = abs(dividend)
    b = abs(divisor)
    quotient = 0

    # Exponential subtraction: test powers of 2 from 31 down to 0
    for k in range(31, -1, -1):
        if (b << k) <= a:
            a -= (b << k)
            quotient += (1 << k)

    # Apply sign
    result = -quotient if negative else quotient

    # Clamp to 32-bit signed integer range
    return min(INT_MAX, max(INT_MIN, result))


if __name__ == "__main__":
    cases = [
        (10, 3, 3),
        (7, -3, -2),
        (0, 1, 0),
        (-1, 1, -1),
        (1, 1, 1),
        (-2147483648, -1, 2147483647),  # Overflow edge case
        (-2147483648, 1, -2147483648),
        (43, 8, 5),
    ]

    print("=" * 60)
    print("LeetCode 29 -- Divide Two Integers (Bit Shift Division)")
    print("=" * 60)
    for dividend, divisor, exp in cases:
        r = divide(dividend, divisor)
        status = "[OK]" if r == exp else "[FAIL]"
        print(f"  {dividend} / {divisor} = {r} (expected {exp}) {status}")

