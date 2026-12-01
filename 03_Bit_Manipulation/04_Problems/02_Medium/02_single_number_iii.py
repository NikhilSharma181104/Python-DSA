# ============================================================
# Single Number III  (LeetCode 260 - Medium)
# ============================================================
# Two elements appear exactly once; all others appear twice.
# Find both unique numbers.
#
# Step 1: XOR all -> xor_ab = a ^ b  (all pairs cancel)
# Step 2: diff = xor_ab & (-xor_ab)
#         This isolates the LOWEST bit where a and b differ.
# Step 3: Partition all numbers by that bit:
#   Group A (bit set):   XOR -> gives a  (all duplicates cancel)
#   Group B (bit clear): XOR -> gives b
#
# [1,2,1,3,2,5]:
#   xor_ab = 3^5 = 6 = 0110
#   diff   = 6 & (-6) = 0010  (bit 1)
#   Group (bit1 set): 2,3,2 -> XOR = 3
#   Group (bit1 clr): 1,1,5 -> XOR = 5
#   Answer: [3, 5] [OK]
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def single_number_iii(nums: List[int]) -> List[int]:
    """
    >>> sorted(single_number_iii([1,2,1,3,2,5]))
    [3, 5]
    >>> sorted(single_number_iii([3,5]))
    [3, 5]
    >>> sorted(single_number_iii([-1,0]))
    [-1, 0]
    """
    xor_ab = 0
    for n in nums:
        xor_ab ^= n

    diff = xor_ab & (-xor_ab)   # lowest differing bit

    a = b = 0
    for n in nums:
        if n & diff:
            a ^= n
        else:
            b ^= n

    return [a, b]


if __name__ == "__main__":
    cases = [
        ([1,2,1,3,2,5], [3,5]),
        ([3,5],         [3,5]),
        ([-1,0],        [-1,0]),
    ]
    for nums, exp in cases:
        r = sorted(single_number_iii(nums[:]))
        print(f"  {nums} -> {r}  {'[OK]' if r==sorted(exp) else '[FAIL]'}")
