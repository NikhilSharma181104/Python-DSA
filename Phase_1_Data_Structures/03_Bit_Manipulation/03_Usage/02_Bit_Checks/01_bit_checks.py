# ============================================================
# Bit Checks -- Testing Number Properties via Bits
# ============================================================
# All operations are O(1) (or O(log n) for popcount loops).
# These are the building blocks used in almost every bit problem.
# ============================================================

from typing import List


def show(n: int, bits: int = 8) -> str:
    return format(n & ((1 << bits) - 1), f'0{bits}b')


# ----------------------------------------------------------
# LC 191: Number of 1 Bits (popcount)  (Easy)
# ----------------------------------------------------------
# Count set bits using Brian Kernighan's algorithm.
# Each n &= n-1 clears the lowest set bit -> loops k times (k = popcount).
# ----------------------------------------------------------
def hamming_weight(n: int) -> int:
    """
    >>> hamming_weight(11)   # 0b1011
    3
    >>> hamming_weight(128)  # 0b10000000
    1
    >>> hamming_weight(4294967293)  # 0b11111111111111111111111111111101
    31
    """
    count = 0
    while n:
        n     &= n - 1   # remove lowest set bit
        count += 1
    return count
    # Alt: return bin(n).count('1')
    # Alt: return n.bit_count()  (Python 3.10+)


# ----------------------------------------------------------
# LC 338: Counting Bits  (Easy)
# ----------------------------------------------------------
# Return array ans where ans[i] = number of 1 bits in i, for 0..n.
#
# DP trick: ans[i] = ans[i >> 1] + (i & 1)
#   i >> 1 is i with the last bit dropped (same as i//2).
#   We already know ans[i>>1]; add 1 if the last bit of i is 1.
#
# [0,1,2,3,4,5] -> [0,1,1,2,1,2]
# ----------------------------------------------------------
def count_bits(n: int) -> List[int]:
    """
    >>> count_bits(5)
    [0, 1, 1, 2, 1, 2]
    >>> count_bits(2)
    [0, 1, 1]
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


# ----------------------------------------------------------
# LC 231: Power of Two  (Easy)
# ----------------------------------------------------------
# A power of 2 has exactly ONE bit set.
# n & (n-1) clears the only set bit -> 0.
# ----------------------------------------------------------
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
    """
    return n > 0 and (n & (n - 1)) == 0


# ----------------------------------------------------------
# LC 342: Power of Four  (Easy)
# ----------------------------------------------------------
# Powers of 4: 1, 4, 16, 64 … = 4^k
# Must be power of 2 AND the single set bit is at an even position.
# 0xAAAAAAAA = 1010...10 (bits at odd positions) must be 0.
# So: is power of 2 AND (n & 0xAAAAAAAA) == 0.
#
# Alt: n > 0 and (n & (n-1))==0 and (n-1) % 3 == 0
#   (because 4^k - 1 = (2^k-1)(2^k+1) is always divisible by 3)
# ----------------------------------------------------------
def is_power_of_four(n: int) -> bool:
    """
    >>> is_power_of_four(16)
    True
    >>> is_power_of_four(5)
    False
    >>> is_power_of_four(1)
    True
    >>> is_power_of_four(8)
    False
    """
    return n > 0 and (n & (n - 1)) == 0 and (n & 0xAAAAAAAA) == 0


# ----------------------------------------------------------
# LC 190: Reverse Bits  (Easy)
# ----------------------------------------------------------
# Reverse the 32-bit binary representation.
# Loop 32 times: shift result left, OR in current LSB of n,
# then shift n right.
# ----------------------------------------------------------
def reverse_bits(n: int) -> int:
    """
    >>> # 43261596:   00000010100101000001111010011100
    >>> # 964176192:  00111001011110000010100101000000
    >>> reverse_bits(43261596)
    964176192
    >>> reverse_bits(4294967293)
    3221225471
    """
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


# ----------------------------------------------------------
# LC 693: Binary Number with Alternating Bits  (Easy)
# ----------------------------------------------------------
# An integer has alternating bits if no two adjacent bits are equal.
# e.g. 5=101, 10=1010, 21=10101
#
# Trick: n ^ (n>>1) should produce all 1s.
# If n has alternating bits, adjacent bits always differ -> XOR=1.
# Then n ^ (n>>1) = 0b111...1 = 2^k - 1 for some k.
# Check: (x & (x+1)) == 0  where x = n ^ (n>>1).
# ----------------------------------------------------------
def has_alternating_bits(n: int) -> bool:
    """
    >>> has_alternating_bits(5)    # 101
    True
    >>> has_alternating_bits(7)    # 111
    False
    >>> has_alternating_bits(11)   # 1011
    False
    >>> has_alternating_bits(10)   # 1010
    True
    """
    x = n ^ (n >> 1)
    return (x & (x + 1)) == 0


# ----------------------------------------------------------
# Extra: Useful bit property checks
# ----------------------------------------------------------
def bit_properties(n: int) -> None:
    """Print a summary of bit properties for n."""
    print(f"\n  n = {n} = {show(n, 16)}")
    print(f"    popcount       : {bin(n).count('1')}")
    print(f"    bit_length     : {n.bit_length()}  (floor log2 = {n.bit_length()-1})")
    print(f"    is_even        : {not (n & 1)}")
    print(f"    is_power_of_2  : {is_power_of_two(n)}")
    print(f"    is_power_of_4  : {is_power_of_four(n)}")
    print(f"    lowest_set_bit : {n & -n}  (= {show(n & -n, 8)})")
    print(f"    trailing_zeros : {(n & -n).bit_length() - 1 if n else 'N/A'}")
    print(f"    alternating    : {has_alternating_bits(n)}")
    print(f"    after n&(n-1)  : {n & (n-1)}  (lowest set bit cleared)")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 191 -- Number of 1 Bits")
    print("=" * 55)
    for n, exp in [(11,3),(128,1),(0,0),(255,8)]:
        r = hamming_weight(n)
        print(f"  {n:3d} = {show(n)} -> {r} bits  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 338 -- Counting Bits")
    print("=" * 55)
    for n, exp in [(5,[0,1,1,2,1,2]),(2,[0,1,1])]:
        r = count_bits(n)
        print(f"  n={n} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 231 -- Power of Two")
    print("=" * 55)
    for n, exp in [(1,True),(16,True),(3,False),(0,False),(1024,True)]:
        r = is_power_of_two(n)
        print(f"  {n:4d}: {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 342 -- Power of Four")
    print("=" * 55)
    for n, exp in [(1,True),(4,True),(16,True),(8,False),(64,True),(2,False)]:
        r = is_power_of_four(n)
        print(f"  {n:3d}: {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 190 -- Reverse Bits")
    print("=" * 55)
    for n, exp in [(43261596,964176192),(4294967293,3221225471)]:
        r = reverse_bits(n)
        print(f"  {n} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 693 -- Alternating Bits")
    print("=" * 55)
    for n, exp in [(5,True),(7,False),(11,False),(10,True),(21,True)]:
        r = has_alternating_bits(n)
        print(f"  {n:2d}={show(n,6)}: {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("Bit Properties Summary")
    print("=" * 55)
    for n in [12, 16, 64, 255]:
        bit_properties(n)
