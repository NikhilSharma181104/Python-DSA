# ============================================================
# Power of Two  (LeetCode 231 - Easy)
# ============================================================
# Return True if n is a power of two.
#
# Key insight: powers of 2 have exactly ONE bit set.
#   n   = 0001000  (only one bit)
#   n-1 = 0000111  (all bits below the set bit flipped)
#   n & (n-1) = 0  ← only works for exactly-one-bit numbers
#
# Edge case: n must be > 0.
#
# Also: count_bits(n) == 1 works but is O(log n) vs O(1).
#
# Time: O(1)  Space: O(1)
# ============================================================


def is_power_of_two(n: int) -> bool:
    """
    >>> is_power_of_two(1)
    True
    >>> is_power_of_two(16)
    True
    >>> is_power_of_two(3)
    False
    >>> is_power_of_two(0)
    False
    >>> is_power_of_two(-4)
    False
    """
    return n > 0 and (n & (n - 1)) == 0


if __name__ == "__main__":
    cases = [
        (1,    True),
        (2,    True),
        (4,    True),
        (16,   True),
        (1024, True),
        (0,    False),
        (3,    False),
        (6,    False),
        (-4,   False),
    ]
    for n, exp in cases:
        r = is_power_of_two(n)
        print(f"  {n:5d}: {r}  {'[OK]' if r==exp else '[FAIL]'}")
