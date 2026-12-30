# ============================================================
# Sum of All Subset XOR Totals  (LeetCode 1863 - Easy)
# ============================================================
# For each subset, compute XOR of its elements. Return sum of all.
#
# Mathematical shortcut:
#   Each bit that is set in ANY number appears in exactly 2^(n-1) subsets.
#   -> Answer = (OR of all nums) * 2^(n-1) = reduce(or_, nums) << (n - 1)
#
# Time:  O(n) optimal  |  O(n * 2^n) brute-force bitmask
# Space: O(1) auxiliary space
# ============================================================

from functools import reduce
from operator import or_
from typing import List


def subset_xor_sum(nums: List[int]) -> int:
    """
    Sum of XOR totals of all subsets (Brute force bitmask).

    Time:  O(n * 2^n)
    Space: O(1) auxiliary space

    >>> subset_xor_sum([1,3])
    6
    >>> subset_xor_sum([5,1,6])
    28
    >>> subset_xor_sum([3,4,5,6,7,8])
    480
    """
    n = len(nums)
    total = 0
    for mask in range(1 << n):
        xor = 0
        for i in range(n):
            if (mask >> i) & 1:
                xor ^= nums[i]
        total += xor
    return total


def subset_xor_sum_fast(nums: List[int]) -> int:
    """
    Sum of XOR totals of all subsets in O(n) time using bit contribution.

    Time:  O(n)
    Space: O(1) auxiliary space

    >>> subset_xor_sum_fast([1,3])
    6
    >>> subset_xor_sum_fast([5,1,6])
    28
    >>> subset_xor_sum_fast([3,4,5,6,7,8])
    480
    """
    return reduce(or_, nums, 0) << (len(nums) - 1) if nums else 0


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    print(subset_xor_sum_fast([5, 1, 6]))
