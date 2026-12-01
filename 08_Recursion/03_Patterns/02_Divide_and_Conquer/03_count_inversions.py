# ============================================================
# Count Inversions
# ============================================================
# An inversion is a pair (i, j) where i < j but arr[i] > arr[j].
# i.e., a pair that is "out of order".
#
# [2, 4, 1, 3, 5]
# Inversions: (2,1), (4,1), (4,3)  → count = 3
#
# Brute force: O(n²) — check every pair.
# D&C approach: piggyback on Merge Sort.
#   During the merge step, when right[j] < left[i],
#   ALL remaining elements in left (from i to end) form
#   inversions with right[j].
#   count += (mid - i + 1)
#
# Time:  O(n log n)  — same as merge sort
# Space: O(n)
# ============================================================

from typing import List, Tuple


def count_inversions(arr: List[int]) -> int:
    """Returns total number of inversions in arr."""
    _, count = merge_sort_count(arr)
    return count


def merge_sort_count(arr: List[int]) -> Tuple[List[int], int]:
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2
    left,  left_count  = merge_sort_count(arr[:mid])
    right, right_count = merge_sort_count(arr[mid:])

    merged, split_count = merge_count(left, right)
    return merged, left_count + right_count + split_count


def merge_count(left: List[int], right: List[int]) -> Tuple[List[int], int]:
    """Merge two sorted arrays and count split inversions."""
    result = []
    inversions = 0
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            # left[i] > right[j]
            # All remaining elements in left (i..end) are > right[j]
            inversions += len(left) - i
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result, inversions


# ----------------------------------------------------------
# Brute force (for verification)
# ----------------------------------------------------------
def count_inversions_brute(arr: List[int]) -> int:
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                count += 1
    return count


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        [2, 4, 1, 3, 5],    # 3
        [5, 4, 3, 2, 1],    # 10 (fully reversed)
        [1, 2, 3, 4, 5],    # 0  (already sorted)
        [1, 3, 2, 3, 1],    # 4
    ]

    for arr in test_cases:
        dc = count_inversions(arr[:])
        bf = count_inversions_brute(arr[:])
        match = "✓" if dc == bf else "✗"
        print(f"{arr}  →  D&C: {dc}, Brute: {bf}  {match}")
