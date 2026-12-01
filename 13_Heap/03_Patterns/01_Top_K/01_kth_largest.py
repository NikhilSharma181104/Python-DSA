# ============================================================
# Kth Largest Element in an Array  (LeetCode 215 - Medium)
# ============================================================
# Find the kth largest element in an unsorted array.
# "Kth largest" means kth in sorted descending order.
# nums = [3,2,1,5,6,4], k=2  →  5
#
# Approach: maintain a min-heap of size k
#   - Heap always holds the k largest elements seen so far
#   - heap[0] (the minimum of the k largest) = kth largest
#
# Time:  O(n log k)   Space: O(k)
# ============================================================

import heapq
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)   # discard smallest — keeps top k

    return min_heap[0]   # smallest of the k largest = kth largest


# ----------------------------------------------------------
# Variant: Kth Smallest — max-heap of size k
# ----------------------------------------------------------
def find_kth_smallest(nums: List[int], k: int) -> int:
    max_heap = []   # store negatives for max-heap behavior

    for num in nums:
        heapq.heappush(max_heap, -num)
        if len(max_heap) > k:
            heapq.heappop(max_heap)   # discard largest — keeps bottom k

    return -max_heap[0]   # largest of the k smallest = kth smallest


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))   # 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # 4
    print(find_kth_smallest([3, 2, 1, 5, 6, 4], 2))  # 2
