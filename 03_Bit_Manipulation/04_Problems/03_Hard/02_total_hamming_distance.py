# ============================================================
# Total Hamming Distance  (LeetCode 477 - Medium/Hard)
# ============================================================
# Sum of Hamming distances between all pairs in nums.
#
# Brute force O(n²) TLEs for large n.
#
# Bit-level insight:
#   For each bit position i, count how many numbers have bit i = 1
#   (call it `ones`) and how many have bit i = 0 (zeros = n - ones).
#   Every (one, zero) pair contributes 1 to the total Hamming distance.
#   Contribution at bit i = ones * zeros.
#   Sum over all 32 bit positions.
#
# [4,14,2] = [0100, 1110, 0010]
#   bit0: ones=0, zeros=3 -> 0
#   bit1: ones=2, zeros=1 -> 2  (14 and 2 have bit1; 4 doesn't)
#   bit2: ones=2, zeros=1 -> 2  (4 and 14 have bit2; 2 doesn't)
#   bit3: ones=1, zeros=2 -> 2  (only 14 has bit3)
#   Total = 0+2+2+2 = 6 [OK]
#
# Time: O(32n) = O(n)  Space: O(1)
# ============================================================

from typing import List


def total_hamming_distance(nums: List[int]) -> int:
    """
    >>> total_hamming_distance([4,14,2])
    6
    >>> total_hamming_distance([4,14,4])
    4
    >>> total_hamming_distance([0])
    0
    """
    n     = len(nums)
    total = 0
    for i in range(32):
        ones  = sum((x >> i) & 1 for x in nums)
        zeros = n - ones
        total += ones * zeros
    return total


# ----------------------------------------------------------
# Brute force for verification (O(n²))
# ----------------------------------------------------------
def total_hamming_brute(nums: List[int]) -> int:
    total = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            xor = nums[i] ^ nums[j]
            while xor:
                total += xor & 1
                xor   >>= 1
    return total


if __name__ == "__main__":
    cases = [([4,14,2],6), ([4,14,4],4), ([0],0), ([1,2,4,8],16)]
    for nums, exp in cases:
        r1 = total_hamming_distance(nums)
        r2 = total_hamming_brute(nums)
        ok = r1 == exp and r2 == exp
        print(f"  {nums}: O(n)={r1}, brute={r2}, expected={exp}  {'[OK]' if ok else '[FAIL]'}")
