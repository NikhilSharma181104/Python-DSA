# ============================================================
# Bitwise AND of Numbers Range  (LeetCode 201 - Medium)
# ============================================================
# Given two integers left and right that represent the range [left, right],
# return the bitwise AND of all numbers in this range, inclusive.
#
# Core Insight:
#   For any bit position that changes between left and right, there MUST
#   be at least one number in the range that has a 0 at that position.
#   Since 0 AND anything is 0, all bits to the right of the common
#   prefix will be wiped to 0!
#
#   Therefore:
#   The result is simply the LONGEST COMMON BINARY PREFIX of left and right,
#   padded with zeros on the right.
#
# Example: left = 5 (0101), right = 7 (0111)
#   Common prefix: '01'
#   Result: 0100 = 4 [OK]
#
# Approach 1: Right-shift both numbers until they are equal, then shift left.
# Approach 2: Brian Kernighan -- repeatedly clear lowest set bit of right (right &= right - 1)
#             until right <= left.
#
# Time: O(log(max(left, right))) = O(1) [at most 32 steps]
# Space: O(1)
# ============================================================

import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def range_bitwise_and_shift(left: int, right: int) -> int:
    """
    Find common prefix by shifting right until left == right, then shifting back.

    >>> range_bitwise_and_shift(5, 7)
    4
    >>> range_bitwise_and_shift(0, 0)
    0
    >>> range_bitwise_and_shift(1, 2147483647)
    0
    >>> range_bitwise_and_shift(6, 7)
    6
    """
    shift = 0
    while left < right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift


def range_bitwise_and_kernighan(left: int, right: int) -> int:
    """
    Brian Kernighan style: clear right's lowest set bit until it is <= left.

    >>> range_bitwise_and_kernighan(5, 7)
    4
    >>> range_bitwise_and_kernighan(0, 0)
    0
    >>> range_bitwise_and_kernighan(1, 2147483647)
    0
    >>> range_bitwise_and_kernighan(6, 7)
    6
    """
    while right > left:
        right &= right - 1
    return right


if __name__ == "__main__":
    cases = [
        (5, 7, 4),
        (0, 0, 0),
        (1, 2147483647, 0),
        (6, 7, 6),
        (12, 15, 12),
        (9, 12, 8),
    ]

    print("=" * 60)
    print("LC 201 -- Bitwise AND of Numbers Range")
    print("=" * 60)
    for l, r, exp in cases:
        res_shift = range_bitwise_and_shift(l, r)
        res_kern  = range_bitwise_and_kernighan(l, r)
        status = "[OK]" if res_shift == exp and res_kern == exp else "[FAIL]"
        print(f"  [{l}, {r}] -> shift={res_shift}, kernighan={res_kern} (exp={exp}) {status}")
