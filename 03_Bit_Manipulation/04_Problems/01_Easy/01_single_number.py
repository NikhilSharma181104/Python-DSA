# ============================================================
# Single Number  (LeetCode 136 - Easy)
# ============================================================
# Every element appears twice except one. Find the unique element.
#
# XOR approach:
#   n ^ n = 0  (duplicate pairs cancel)
#   n ^ 0 = n  (unique element survives)
#   XOR all elements -> result is the single number
#
# [4,1,2,1,2]:
#   4^1=5, 5^2=7, 7^1=6, 6^2=4  -> 4 [OK]
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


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


if __name__ == "__main__":
    cases = [([2,2,1],1), ([4,1,2,1,2],4), ([1],1), ([0,0,5],5)]
    for nums, exp in cases:
        r = single_number(nums[:])
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
