# ============================================================
# Subsets II  (LeetCode 90 - Medium)
# ============================================================
# nums may contain duplicates. Return all unique subsets.
#
# Key Insight:
#   Sort first so duplicates are adjacent. Each bitmask generates
#   a canonical tuple; a set filters out duplicate subsets.
#
# Time:  O(n log n + n * 2^n)
# Space: O(n * 2^n)
# ============================================================

from typing import List


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """
    Return all unique subsets from an array with possible duplicates.

    Time:  O(n log n + n * 2^n)
    Space: O(n * 2^n)

    >>> sorted(subsets_with_dup([1,2,2]))
    [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    >>> sorted(subsets_with_dup([0]))
    [[], [0]]
    """
    nums.sort()
    n = len(nums)
    seen = set()
    result = []
    for mask in range(1 << n):
        subset = tuple(nums[i] for i in range(n) if (mask >> i) & 1)
        if subset not in seen:
            seen.add(subset)
            result.append(list(subset))
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    print(sorted(subsets_with_dup([1, 2, 2])))
