# ============================================================
# Dijkstra Problems
# ============================================================

import heapq
from collections import defaultdict
from typing import List


# ----------------------------------------------------------
# Problem 1: Network Delay Time  (LeetCode 743 - Medium)
# ----------------------------------------------------------
# n nodes, directed weighted edges. Signal sent from node k.
# Return time for ALL nodes to receive signal, or -1 if impossible.
# = Dijkstra from k, return max of all shortest distances.
# Time: O(E log V)  Space: O(V+E)
# ----------------------------------------------------------
def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {i: float("inf") for i in range(1, n + 1)}
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    max_dist = max(dist.values())
    return max_dist if max_dist < float("inf") else -1


# ----------------------------------------------------------
# Problem 2: Path With Minimum Effort  (LeetCode 1631 - Medium)
# ----------------------------------------------------------
# Grid of heights. Move in 4 directions.
# Effort = max absolute height difference along path.
# Find path from top-left to bottom-right with min effort.
# Modified Dijkstra: dist[r][c] = min effort to reach (r,c)
# Time: O(m*n log(m*n))
# ----------------------------------------------------------
def minimum_effort_path(heights: List[List[int]]) -> int:
    rows, cols = len(heights), len(heights[0])
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]   # (effort, row, col)

    while heap:
        e, r, c = heapq.heappop(heap)
        if e > effort[r][c]:
            continue
        if r == rows - 1 and c == cols - 1:
            return e
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_effort = max(e, abs(heights[nr][nc] - heights[r][c]))
                if new_effort < effort[nr][nc]:
                    effort[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))
    return 0


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("Network delay:", network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2))  # 2
    print("Network delay:", network_delay_time([[1,2,1]], 2, 2))                  # -1

    heights = [[1,2,2],[3,8,2],[5,3,5]]
    print("Min effort:", minimum_effort_path(heights))   # 2
