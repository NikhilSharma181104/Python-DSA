# ============================================================
# Network Delay Time  (LeetCode 743 - Medium)
# ============================================================
# Dijkstra from source k — return max of all shortest distances.
# See 03_Patterns/04_Shortest_Path/01_dijkstra_problems.py
# Time: O(E log V)  Space: O(V+E)
# ============================================================

import heapq
from collections import defaultdict
from typing import List


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {i: float("inf") for i in range(1, n + 1)}
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    max_d = max(dist.values())
    return max_d if max_d < float("inf") else -1


if __name__ == "__main__":
    print(network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2))   # 2
    print(network_delay_time([[1,2,1]], 2, 2))                    # -1
