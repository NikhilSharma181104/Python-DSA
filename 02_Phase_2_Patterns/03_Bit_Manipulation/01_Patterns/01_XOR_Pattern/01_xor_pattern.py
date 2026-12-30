# ============================================================
# XOR Pattern -- All Sub-Patterns
# ============================================================
# XOR properties that make all these work:
#   n ^ 0 = n      (identity)
#   n ^ n = 0      (self-inverse / cancellation)
#   commutative + associative  -> order doesn't matter
#
# Consequence: XOR all elements where every number appears
# twice -> all pairs cancel -> only the unique element remains.
# ============================================================

from typing import List
from functools import reduce


# ----------------------------------------------------------
# LC 136: Single Number  (Easy)
# ----------------------------------------------------------
# Every element appears twice except one. Find it.
# XOR all: duplicates cancel, unique survives.
#
# [4,1,2,1,2] -> 4^1^2^1^2 = 4^(1^1)^(2^2) = 4^0^0 = 4
# Time: O(n)  Space: O(1)
# ----------------------------------------------------------
def single_number(nums: List[int]) -> int:
    """
    >>> single_number([2,2,1])
    1
    >>> single_number([4,1,2,1,2])
    4
    >>> single_number([1])
    1
    """
    result = 0
    for n in nums:
        result ^= n
    return result
    # Pythonic: return reduce(lambda a,b: a^b, nums)


# ----------------------------------------------------------
# LC 137: Single Number II  (Medium)
# ----------------------------------------------------------
# Every element appears THREE times except one. Find it.
# XOR doesn't work here -- count bits modulo 3.
#
# For each bit position: sum of that bit across all numbers.
# If the unique number has that bit set, sum % 3 == 1.
#
# Bit counting approach:
#   For each of 32 bit positions, count how many numbers
#   have that bit set. Remainder mod 3 gives the unique's bit.
#
# [2,2,3,2] -> bits:
#   bit0: 0+0+1+0=1, 1%3=1 -> unique has bit0
#   bit1: 1+1+1+1=4, 4%3=1 -> unique has bit1
#   -> unique = 0b11 = 3 [OK]
# Time: O(32n) = O(n)  Space: O(1)
# ----------------------------------------------------------
def single_number_ii(nums: List[int]) -> int:
    """
    >>> single_number_ii([2,2,3,2])
    3
    >>> single_number_ii([0,1,0,1,0,1,99])
    99
    """
    result = 0
    for i in range(32):
        bit_sum = sum((n >> i) & 1 for n in nums) % 3
        if bit_sum:
            result |= (bit_sum << i)
    # Handle Python's arbitrary-precision (sign bit)
    if result >= (1 << 31):
        result -= (1 << 32)
    return result


# ----------------------------------------------------------
# LC 260: Single Number III  (Medium)
# ----------------------------------------------------------
# Exactly TWO elements appear once; all others appear twice.
# Find both unique numbers.
#
# Step 1: XOR all -> xor_ab = a ^ b  (all pairs cancel)
# Step 2: Find any differing bit: diff = xor_ab & (-xor_ab)
#         (the lowest set bit -- differs between a and b)
# Step 3: Partition all numbers by that bit.
#         Group 1 (bit set):   contains a but not b
#         Group 2 (bit clear): contains b but not a
#         XOR each group -> gives a and b.
#
# [1,2,1,3,2,5] -> xor=3^5=6=0110
#   diff = 6&(-6) = 0010
#   Group(bit1 set): 2,3,2 -> XOR=3
#   Group(bit1 clr): 1,1,5 -> XOR=5
#   Answer: (3,5)  [OK]
# ----------------------------------------------------------
def single_number_iii(nums: List[int]) -> List[int]:
    """
    >>> sorted(single_number_iii([1,2,1,3,2,5]))
    [3, 5]
    >>> sorted(single_number_iii([3,5]))
    [3, 5]
    """
    xor_ab = 0
    for n in nums:
        xor_ab ^= n                     # step 1: xor_ab = a ^ b

    diff = xor_ab & (-xor_ab)           # step 2: lowest differing bit

    a = b = 0
    for n in nums:                      # step 3: partition by diff bit
        if n & diff:
            a ^= n
        else:
            b ^= n

    return [a, b]


# ----------------------------------------------------------
# LC 268: Missing Number  (Easy)
# ----------------------------------------------------------
# Array contains n distinct numbers from [0..n]. Find missing.
#
# Approach: XOR all indices [0..n] with all array values.
# Every present number appears twice (once as index, once as value)
# -> cancels. Missing number appears only once (as index) -> survives.
#
# [3,0,1] -> XOR(0^1^2^3) ^ XOR(3^0^1) = 2 [OK]
# ----------------------------------------------------------
def missing_number(nums: List[int]) -> int:
    """
    >>> missing_number([3,0,1])
    2
    >>> missing_number([0,1])
    2
    >>> missing_number([9,6,4,2,3,5,7,0,1])
    8
    """
    result = len(nums)                  # start with n (index not in array loop)
    for i, n in enumerate(nums):
        result ^= i ^ n
    return result
    # Alt: return n*(n+1)//2 - sum(nums)  [math approach]``


# ----------------------------------------------------------
# LC 461: Hamming Distance  (Easy)
# ----------------------------------------------------------
# Count positions where two integers differ in their bits.
# = number of set bits in x ^ y
# ----------------------------------------------------------
def hamming_distance(x: int, y: int) -> int:
    """
    >>> hamming_distance(1, 4)
    2
    >>> hamming_distance(3, 1)
    1
    """
    xor = x ^ y
    count = 0
    while xor:
        count += xor & 1
        xor >>= 1
    return count
    # Pythonic: return bin(x^y).count('1')


# ----------------------------------------------------------
# LC 477: Total Hamming Distance  (Medium)
# ----------------------------------------------------------
# Sum of Hamming distances between all pairs.
# Brute force O(n²) TLEs. Better: for each bit position,
# count numbers with that bit set (ones) and unset (zeros).
# Pairs that differ at this bit = ones * zeros.
#
# [4,14,2] = [0100, 1110, 0010]
# bit0: 0,0,0 -> ones=0, zeros=3 -> 0*3=0
# bit1: 0,1,1 -> ones=2, zeros=1 -> 2*1=2
# bit2: 1,1,0 -> ones=2, zeros=1 -> 2*1=2
# bit3: 0,1,0 -> ones=1, zeros=2 -> 1*2=2
# Total = 0+2+2+2 = 6  [OK]
# ----------------------------------------------------------
def total_hamming_distance(nums: List[int]) -> int:
    """
    >>> total_hamming_distance([4,14,2])
    6
    >>> total_hamming_distance([4,14,4])
    4
    """
    n     = len(nums)
    total = 0
    for i in range(32):
        ones  = sum((x >> i) & 1 for x in nums)
        zeros = n - ones
        total += ones * zeros
    return total


# ----------------------------------------------------------
# XOR Swap (no temp variable)
# ----------------------------------------------------------
def xor_swap_demo() -> None:
    a, b = 42, 17
    print(f"Before: a={a}, b={b}")
    a ^= b   # a = a^b
    b ^= a   # b = (a^b)^b = a  (original a)
    a ^= b   # a = (a^b)^a = b  (original b)
    print(f"After:  a={a}, b={b}  (swapped [OK])")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 136 -- Single Number")
    print("=" * 55)
    for nums, exp in [([2,2,1],1),([4,1,2,1,2],4),([1],1)]:
        r = single_number(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 137 -- Single Number II")
    print("=" * 55)
    for nums, exp in [([2,2,3,2],3),([0,1,0,1,0,1,99],99)]:
        r = single_number_ii(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 260 -- Single Number III")
    print("=" * 55)
    for nums, exp in [([1,2,1,3,2,5],[3,5]),([3,5],[3,5])]:
        r = sorted(single_number_iii(nums[:]))
        print(f"  {nums} -> {r}  {'[OK]' if r==sorted(exp) else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 268 -- Missing Number")
    print("=" * 55)
    for nums, exp in [([3,0,1],2),([0,1],2),([9,6,4,2,3,5,7,0,1],8)]:
        r = missing_number(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 461 -- Hamming Distance")
    print("=" * 55)
    for x, y, exp in [(1,4,2),(3,1,1),(93,73,2)]:
        r = hamming_distance(x, y)
        print(f"  hamming({x},{y}) = {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 477 -- Total Hamming Distance")
    print("=" * 55)
    for nums, exp in [([4,14,2],6),([4,14,4],4)]:
        r = total_hamming_distance(nums)
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("XOR Swap")
    print("=" * 55)
    xor_swap_demo()
