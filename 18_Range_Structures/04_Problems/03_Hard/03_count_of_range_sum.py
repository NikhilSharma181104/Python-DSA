# ============================================================
# Count of Range Sum  (LeetCode 327 - Hard)
# ============================================================
# Count the number of range sums S(i,j) = prefix[j+1] - prefix[i]
# where lower <= S(i,j) <= upper.
#
# Merge Sort approach (O(n log n)):
#   Build prefix sums. Count pairs (i,j) where i<j and
#   lower <= prefix[j] - prefix[i] <= upper.
#
#   During merge of left/right halves:
#     For each prefix[j] in right, use two pointers to count
#     how many prefix[i] in (sorted) left satisfy:
#       prefix[j] - upper <= prefix[i] <= prefix[j] - lower
#
# BIT approach: coordinate compress prefix sums + query range.
#
# nums=[-2,5,-1], lower=-2, upper=2:
#   prefix = [0,-2,3,2]
#   Pairs: (0,1): -2 ✓, (0,3): 2 ✓, (1,2): 5 ✗, (1,3): 4 ✗, (2,3): -1 ✓
#   Count = 3 ✓
#
# Time: O(n log n)  Space: O(n)
# ============================================================

from typing import List


def count_range_sum(nums: List[int], lower: int, upper: int) -> int:
    """
    >>> count_range_sum([-2,5,-1], -2, 2)
    3
    >>> count_range_sum([0], 0, 0)
    1
    >>> count_range_sum([0,-3,1,-2], -4, 2)
    8
    """
    prefix = [0]
    for n in nums:
        prefix.append(prefix[-1] + n)

    def merge_count(arr: List[int]) -> int:
        if len(arr) <= 1:
            return 0
        mid   = len(arr) >> 1
        left  = arr[:mid]
        right = arr[mid:]
        count = merge_count(left) + merge_count(right)

        # Count pairs: for each right[j], count left[i] where
        # lower <= right[j] - left[i] <= upper
        # i.e. right[j] - upper <= left[i] <= right[j] - lower
        lo = hi = 0
        for rj in right:
            while lo < len(left) and left[lo] <  rj - upper: lo += 1
            while hi < len(left) and left[hi] <= rj - lower: hi += 1
            count += hi - lo

        # Standard merge
        merged = []
        li = ri = 0
        while li < len(left) and ri < len(right):
            if left[li] <= right[ri]:
                merged.append(left[li]); li += 1
            else:
                merged.append(right[ri]); ri += 1
        merged.extend(left[li:])
        merged.extend(right[ri:])
        arr[:] = merged
        return count

    return merge_count(prefix)


if __name__ == "__main__":
    cases = [
        ([-2,5,-1],  -2, 2, 3),
        ([0],         0, 0, 1),
        ([0,-3,1,-2],-4, 2, 8),
        ([-1],       -1, 0, 1),
    ]
    for nums, lo, hi, exp in cases:
        r = count_range_sum(nums, lo, hi)
        print(f"  nums={nums}, lower={lo}, upper={hi} → {r}  "
              f"{'✓' if r==exp else '✗'}")
