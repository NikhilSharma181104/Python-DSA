# ============================================================
# Running Sum of 1D Array  (LeetCode 1480 - Easy)
# ============================================================
# Return running sum where runningSum[i] = sum(nums[0..i]).
# This IS the prefix sum array (no separate query step needed).
#
# nums = [1, 2, 3, 4]
# running = [1, 3, 6, 10]
#
# Time: O(n)  Space: O(1) extra (modify in place or O(n) output)
# ============================================================

from typing import List
from itertools import accumulate


def running_sum(nums: List[int]) -> List[int]:
    """
    >>> running_sum([1,2,3,4])
    [1, 3, 6, 10]
    >>> running_sum([1,1,1,1,1])
    [1, 2, 3, 4, 5]
    >>> running_sum([3,1,2,10,1])
    [3, 4, 6, 16, 17]
    """
    result = nums[:]
    for i in range(1, len(result)):
        result[i] += result[i - 1]
    return result


def running_sum_accumulate(nums: List[int]) -> List[int]:
    """Pythonic one-liner using itertools.accumulate."""
    return list(accumulate(nums))


if __name__ == "__main__":
    cases = [
        ([1,2,3,4],        [1,3,6,10]),
        ([1,1,1,1,1],      [1,2,3,4,5]),
        ([3,1,2,10,1],     [3,4,6,16,17]),
    ]
    for nums, exp in cases:
        r1 = running_sum(nums[:])
        r2 = running_sum_accumulate(nums)
        ok = r1 == exp and r2 == exp
        print(f"  {nums} → {r1}  {'✓' if ok else '✗'}")
