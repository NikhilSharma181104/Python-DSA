# ============================================================
# Min Cost to Connect All Points  (LeetCode 1584 - Medium)
# ============================================================
# MST on 2D points using Manhattan distance.
# Prim's with lazy heap — no need to build full edge list.
# See 03_Patterns/05_Spanning_Tree/02_prims.py
# Time: O(n² log n)  Space: O(n)
# ============================================================

import heapq
from typing import List


def min_cost_connect_points(points: List[List[int]]) -> int:
    n       = len(points)
    visited = set()
    heap    = [(0, 0)]
    total   = 0

    while len(visited) < n:
        cost, i = heapq.heappop(heap)
        if i in visited:
            continue
        visited.add(i)
        total += cost
        for j in range(n):
            if j not in visited:
                d = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
                heapq.heappush(heap, (d, j))

    return total


if __name__ == "__main__":
    print(min_cost_connect_points([[0,0],[2,2],[3,10],[5,2],[7,0]]))  # 20
    print(min_cost_connect_points([[3,12],[-2,5],[-4,1]]))            # 18
