# ============================================================
# Kth Largest Element in an Array  (LeetCode 215 - Medium)
# ============================================================
# See 03_Patterns/01_Top_K/01_kth_largest.py for full explanation.
# ============================================================
import heapq
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]


if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))   # 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # 4
