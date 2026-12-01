# ============================================================
# Heap Sort
# ============================================================
# Sort an array using the heap property.
#
# Two phases:
#   1. Build a MAX-HEAP from the array           O(n)
#   2. Repeatedly extract max to sorted position O(n log n)
#
# Array [4, 10, 3, 5, 1]:
#
# Phase 1 — heapify:
#   [10, 5, 3, 4, 1]   ← valid max-heap
#
# Phase 2 — extract max to end, re-heapify remainder:
#   Swap 10 and 1 → [1, 5, 3, 4, | 10]  sift down →  [5, 4, 3, 1, | 10]
#   Swap 5  and 1 → [1, 4, 3, | 5, 10]  sift down →  [4, 1, 3, | 5, 10]
#   Swap 4  and 3 → [3, 1, | 4, 5, 10]  sift down →  [3, 1, | 4, 5, 10]
#   Swap 3  and 1 → [1, | 3, 4, 5, 10]  done
#   Result: [1, 3, 4, 5, 10]
#
# Time:  O(n log n)  — O(n) heapify + O(n log n) extraction
# Space: O(1)        — in-place, no extra array
# NOT stable         — equal elements may swap
# ============================================================

from typing import List


def heap_sort(arr: List[int]) -> None:
    """Sort arr in-place in ascending order."""
    n = len(arr)

    # Phase 1: Build max-heap
    # Start from last internal node down to root
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, n, i)

    # Phase 2: Extract elements one by one
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]   # move max to sorted end
        _sift_down(arr, end, 0)               # restore heap on reduced size


def _sift_down(arr: List[int], size: int, i: int) -> None:
    """Sift down node at index i within arr[0:size]."""
    while True:
        largest = i
        left  = 2 * i + 1
        right = 2 * i + 2

        if left < size and arr[left] > arr[largest]:
            largest = left
        if right < size and arr[right] > arr[largest]:
            largest = right

        if largest == i:
            break

        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        [4, 10, 3, 5, 1],
        [1],
        [5, 4, 3, 2, 1],   # reverse sorted
        [1, 2, 3, 4, 5],   # already sorted
        [3, 3, 1, 2, 3],   # duplicates
    ]

    for arr in test_cases:
        original = arr[:]
        heap_sort(arr)
        print(f"  {original} → {arr}")
