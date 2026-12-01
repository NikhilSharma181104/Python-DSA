# ============================================================
# Quick Select — Kth Largest / Kth Smallest
# ============================================================
# Find the Kth largest element WITHOUT fully sorting the array.
#
# Idea (from Quick Sort's partition step):
#   - Pick a pivot, partition array into [< pivot] [pivot] [> pivot]
#   - Pivot lands at index p
#   - If p == k-1  → pivot IS the answer
#   - If p <  k-1  → answer is in right partition
#   - If p >  k-1  → answer is in left partition
#   Only ONE side is recursed — the other is discarded.
#
# Example: [3,2,1,5,6,4], k=2 (2nd largest = 5)
#
#   pivot=4 → [3,2,1] [4] [5,6] → pivot at index 3, k-1=1 → go right
#   pivot=6 → [5] [6] [] → pivot at index 1 (of subarray), found!
#
# Time:  O(n) average,  O(n²) worst (sorted input + bad pivot)
# Space: O(1) iterative,  O(log n) recursive stack (average)
# ============================================================

from typing import List
import random


def find_kth_largest(nums: List[int], k: int) -> int:
    """Returns the kth largest element (1-indexed)."""
    target = len(nums) - k   # kth largest = (n-k)th smallest (0-indexed)

    def partition(lo: int, hi: int) -> int:
        # Randomise pivot to avoid O(n²) worst case
        rand = random.randint(lo, hi)
        nums[rand], nums[hi] = nums[hi], nums[rand]

        pivot = nums[hi]
        store = lo   # boundary between < pivot and >= pivot

        for i in range(lo, hi):
            if nums[i] <= pivot:
                nums[store], nums[i] = nums[i], nums[store]
                store += 1

        nums[store], nums[hi] = nums[hi], nums[store]
        return store   # pivot's final position

    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        pivot_idx = partition(lo, hi)
        if pivot_idx == target:
            return nums[pivot_idx]
        elif pivot_idx < target:
            lo = pivot_idx + 1   # answer is to the right
        else:
            hi = pivot_idx - 1   # answer is to the left

    return -1   # never reached with valid k


# ----------------------------------------------------------
# Variant: Kth Smallest
# ----------------------------------------------------------
def find_kth_smallest(nums: List[int], k: int) -> int:
    target = k - 1   # kth smallest = (k-1)th index when 0-indexed

    def partition(lo: int, hi: int) -> int:
        rand = random.randint(lo, hi)
        nums[rand], nums[hi] = nums[hi], nums[rand]
        pivot = nums[hi]
        store = lo
        for i in range(lo, hi):
            if nums[i] <= pivot:
                nums[store], nums[i] = nums[i], nums[store]
                store += 1
        nums[store], nums[hi] = nums[hi], nums[store]
        return store

    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        p = partition(lo, hi)
        if p == target:
            return nums[p]
        elif p < target:
            lo = p + 1
        else:
            hi = p - 1
    return -1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums = [3, 2, 1, 5, 6, 4]
    print("2nd largest:", find_kth_largest(nums[:], 2))    # 5
    print("3rd largest:", find_kth_largest(nums[:], 3))    # 4
    print("2nd smallest:", find_kth_smallest(nums[:], 2))  # 2
