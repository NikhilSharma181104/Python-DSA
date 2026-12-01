# ============================================================
# Merge Sort Pattern (Divide & Conquer)
# ============================================================
# The canonical D&C algorithm.
#
# DIVIDE:   split array in half   → left, right
# CONQUER:  recursively sort each half
# COMBINE:  merge two sorted halves into one sorted array
#
# Call tree for [5, 3, 1, 4, 2]:
#
#              [5,3,1,4,2]
#             /            \
#         [5,3,1]          [4,2]
#         /     \          /   \
#       [5,3]  [1]       [4]   [2]
#       /   \
#     [5]   [3]
#         merge pairs back up ↑
#
# Time:  O(n log n)  — log n levels, O(n) work per level
# Space: O(n)        — temporary arrays during merge
# ============================================================

from typing import List


def merge_sort(arr: List[int]) -> List[int]:
    # Base case: single element is already sorted
    if len(arr) <= 1:
        return arr

    # DIVIDE
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])   # CONQUER left
    right = merge_sort(arr[mid:])   # CONQUER right

    # COMBINE
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """Merge two sorted arrays into one sorted array. O(n)"""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ----------------------------------------------------------
# In-place merge sort (no extra slices — uses indices)
# ----------------------------------------------------------
def merge_sort_inplace(arr: List[int], lo: int, hi: int) -> None:
    if lo >= hi:
        return

    mid = (lo + hi) // 2
    merge_sort_inplace(arr, lo, mid)
    merge_sort_inplace(arr, mid + 1, hi)
    merge_inplace(arr, lo, mid, hi)


def merge_inplace(arr: List[int], lo: int, mid: int, hi: int) -> None:
    left  = arr[lo : mid + 1]
    right = arr[mid + 1 : hi + 1]
    i = j = 0
    k = lo

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]; i += 1
        else:
            arr[k] = right[j]; j += 1
        k += 1

    while i < len(left):
        arr[k] = left[i]; i += 1; k += 1
    while j < len(right):
        arr[k] = right[j]; j += 1; k += 1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    arr = [5, 3, 1, 4, 2]
    print("Original:", arr)
    print("Sorted:  ", merge_sort(arr))   # [1, 2, 3, 4, 5]

    arr2 = [5, 3, 1, 4, 2]
    merge_sort_inplace(arr2, 0, len(arr2) - 1)
    print("In-place:", arr2)              # [1, 2, 3, 4, 5]
