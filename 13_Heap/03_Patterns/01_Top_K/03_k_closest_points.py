# ============================================================
# K Closest Points to Origin  (LeetCode 973 - Medium)
# ============================================================
# Given points on a 2D plane, return the k closest to (0,0).
# Distance = sqrt(x² + y²)  — skip sqrt, compare x²+y² directly.
#
# points = [[1,3],[-2,2]],  k=1  →  [[-2,2]]
#   dist([1,3])  = 10
#   dist([-2,2]) = 8  ← closer
#
# Approach: max-heap of size k, keyed by distance (negated)
#   - Heap holds the k closest points seen so far
#   - When full, pop the farthest if current is closer
#
# Time:  O(n log k)   Space: O(k)
# ============================================================

import heapq
from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    # Max-heap of size k: store (-distance, x, y)
    max_heap = []

    for x, y in points:
        dist = x * x + y * y
        heapq.heappush(max_heap, (-dist, x, y))
        if len(max_heap) > k:
            heapq.heappop(max_heap)   # remove farthest

    return [[x, y] for _, x, y in max_heap]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(k_closest([[1, 3], [-2, 2]], 1))
    # [[-2, 2]]  — dist=8 < dist=10

    print(k_closest([[3, 3], [5, -1], [-2, 4]], 2))
    # [[3,3],[-2,4]]  — distances: 18, 26, 20
    # Two closest: 18 and 20
