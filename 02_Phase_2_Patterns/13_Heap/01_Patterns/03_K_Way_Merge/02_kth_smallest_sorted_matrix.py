# ============================================================
# Kth Smallest Element in a Sorted Matrix  (LeetCode 378 - Medium)
# ============================================================
# Matrix where each row and column is sorted.
# Find the kth smallest element.
#
# matrix = [[1, 5, 9],
#            [10,11,13],
#            [12,13,15]],  k=8  →  13
#
# Treat each ROW as a sorted list → k-way merge of n rows.
# Heap: (value, row, col)
# Pop k times — kth pop is the answer.
#
# Time:  O(k log n)  n=rows
# Space: O(n)
# ============================================================

import heapq
from typing import List


def kth_smallest(matrix: List[List[int]], k: int) -> int:
    n = len(matrix)
    # Seed with first element of each row
    heap = [(matrix[r][0], r, 0) for r in range(n)]
    heapq.heapify(heap)

    val = 0
    for _ in range(k):
        val, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))

    return val


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    matrix = [[1, 5, 9],
              [10, 11, 13],
              [12, 13, 15]]

    for k in [1, 5, 8, 9]:
        print(f"  k={k} → {kth_smallest(matrix, k)}")
    # k=1→1, k=5→11, k=8→13, k=9→15
