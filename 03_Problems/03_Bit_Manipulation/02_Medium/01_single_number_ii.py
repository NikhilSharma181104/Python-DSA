# ============================================================
# Single Number II  (LeetCode 137 - Medium)
# ============================================================
# Every element appears THREE times except one. Find the unique.
#
# XOR alone doesn't cancel triples. Instead: count each bit
# position modulo 3. If the unique number has that bit set,
# the sum mod 3 at that position = 1.
#
# [2,2,3,2] -> bits:
#   bit0: 0+0+1+0=1, 1%3=1 -> unique has bit0
#   bit1: 1+1+1+1=4, 4%3=1 -> unique has bit1
#   -> unique = 0b11 = 3 [OK]
#
# Two-variable trick (ones, twos):
#   'ones'  holds bits seen exactly 1 time (mod 3).
#   'twos'  holds bits seen exactly 2 times (mod 3).
#   A bit in ones AND twos -> seen 3 times -> clear both.
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def single_number_bit_count(nums: List[int]) -> int:
    """Bit-counting approach: O(32n) = O(n)."""
    result = 0
    for i in range(32):
        bit_sum = sum((n >> i) & 1 for n in nums) % 3
        if bit_sum:
            result |= (bit_sum << i)
    # Handle Python sign: if result is >= 2^31, convert to negative
    if result >= (1 << 31):
        result -= (1 << 32)
    return result


def single_number_ones_twos(nums: List[int]) -> int:
    """
    Two-variable trick: ones/twos track 1-count and 2-count mod 3.

    >>> single_number_ones_twos([2,2,3,2])
    3
    >>> single_number_ones_twos([0,1,0,1,0,1,99])
    99
    """
    ones = twos = 0
    for n in nums:
        ones  = (ones ^ n) & ~twos   # add to ones if not in twos
        twos  = (twos ^ n) & ~ones   # add to twos if not in ones
    return ones


if __name__ == "__main__":
    cases = [([2,2,3,2],3), ([0,1,0,1,0,1,99],99), ([-2,-2,1,-2],1)]
    print("=== Bit Count Method ===")
    for nums, exp in cases:
        r = single_number_bit_count(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
    print("=== Ones/Twos Trick ===")
    for nums, exp in cases:
        r = single_number_ones_twos(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
