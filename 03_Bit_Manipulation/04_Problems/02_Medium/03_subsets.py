# ============================================================
# Subsets  (LeetCode 78 - Medium)
# ============================================================
# Return all possible subsets (power set) of distinct integers.
#
# Bit enumeration: n elements -> 2^n subsets.
# For mask in [0, 2^n): if bit i is set -> include nums[i].
#
# nums=[1,2,3], n=3:
#   mask=000: []
#   mask=001: [1]
#   mask=010: [2]
#   mask=011: [1,2]
#   mask=100: [3]
#   mask=101: [1,3]
#   mask=110: [2,3]
#   mask=111: [1,2,3]
#
# Time: O(n * 2^n)  Space: O(n * 2^n)
# ============================================================

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    """
    >>> sorted(subsets([1,2,3]))
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    >>> subsets([0])
    [[], [0]]
    """
    n      = len(nums)
    result = []
    for mask in range(1 << n):
        result.append([nums[i] for i in range(n) if (mask >> i) & 1])
    return result


if __name__ == "__main__":
    cases = [
        ([1,2,3], 8),   # 2^3 = 8 subsets
        ([0],     2),   # 2^1 = 2
    ]
    for nums, exp_count in cases:
        r = subsets(nums[:])
        print(f"  nums={nums}: {len(r)} subsets  {'[OK]' if len(r)==exp_count else '[FAIL]'}")
        for s in sorted(r):
            print(f"    {s}")
