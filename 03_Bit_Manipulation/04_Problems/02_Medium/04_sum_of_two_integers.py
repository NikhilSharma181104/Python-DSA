# ============================================================
# Sum of Two Integers  (LeetCode 371 - Medium)
# ============================================================
# Add two integers WITHOUT using + or -.
#
# Binary addition facts:
#   sum_bits  = a ^ b   (XOR: adds without carry)
#   carry     = (a & b) << 1  (AND: where carry occurs, shifted left)
# Repeat until carry = 0.
#
# a=1=001, b=3=011:
#   round1: sum=001^011=010, carry=(001&011)<<1=001<<1=010
#   round2: sum=010^010=000, carry=(010&010)<<1=010<<1=100
#   round3: sum=000^100=100, carry=(000&100)<<1=000
#   -> 100 = 4 [OK]
#
# Python complication: Python integers are arbitrary-precision
# (no 32-bit overflow). Mask to 32 bits throughout.
#
# Time: O(1) (max 32 iterations)  Space: O(1)
# ============================================================


def get_sum(a: int, b: int) -> int:
    """
    Add without + or -.

    >>> get_sum(1, 2)
    3
    >>> get_sum(2, 3)
    5
    >>> get_sum(-1, 1)
    0
    >>> get_sum(-3, 2)
    -1
    """
    MASK = 0xFFFFFFFF   # 32-bit mask
    MAX  = 0x7FFFFFFF   # max positive 32-bit signed

    while b & MASK:
        carry = ((a & b) << 1) & MASK
        a     = (a ^ b) & MASK
        b     = carry

    # If a > MAX, it's a negative number in 32-bit two's complement
    return a if a <= MAX else ~(a ^ MASK)


if __name__ == "__main__":
    cases = [(1,2,3),(2,3,5),(-1,1,0),(-3,2,-1),(0,0,0),(-10,-5,-15)]
    for a, b, exp in cases:
        r = get_sum(a, b)
        print(f"  {a} + {b} = {r}  {'[OK]' if r==exp else '[FAIL]'}")
