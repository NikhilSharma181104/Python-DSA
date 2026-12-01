# ============================================================
# Reverse Bits  (LeetCode 190 - Easy)
# ============================================================
# Reverse the bits of a 32-bit unsigned integer.
#
# Approach: loop 32 times.
#   Each iteration: shift result left by 1, OR in the LSB of n,
#   then shift n right by 1.
#
# n = 43261596 = 00000010100101000001111010011100
# reversed     = 00111001011110000010100101000000
#              = 964176192
#
# Time: O(32) = O(1)  Space: O(1)
# ============================================================


def reverse_bits(n: int) -> int:
    """
    >>> reverse_bits(43261596)
    964176192
    >>> reverse_bits(4294967293)
    3221225471
    >>> reverse_bits(0)
    0
    """
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)   # grab LSB of n, shift into result
        n >>= 1
    return result


if __name__ == "__main__":
    cases = [
        (43261596,    964176192),
        (4294967293,  3221225471),
        (0,           0),
        (1,           2147483648),
    ]
    for n, exp in cases:
        r = reverse_bits(n)
        print(f"  {n:>11} -> {r:<12}  {'[OK]' if r==exp else '[FAIL]'}")
