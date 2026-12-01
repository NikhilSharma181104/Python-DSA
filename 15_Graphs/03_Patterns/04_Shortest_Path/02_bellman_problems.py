# ============================================================
# Bellman-Ford Problems
# ============================================================

from typing import List


# ----------------------------------------------------------
# Problem 1: Cheapest Flights Within K Stops  (LeetCode 787 - Medium)
# ----------------------------------------------------------
# n cities, flights (src, dst, price).
# Find cheapest price from src to dst with at most k stops.
# (k stops = k+1 edges)
#
# Use Bellman-Ford relaxing edges exactly k+1 times.
# Key: use a COPY of dist each pass to ensure we don't use
# more than one new edge per relaxation round.
#
# Time: O(k * E)  Space: O(V)
# ----------------------------------------------------------
def find_cheapest_price(n: int, flights: List[List[int]],
                        src: int, dst: int, k: int) -> int:
    dist = [float("inf")] * n
    dist[src] = 0

    for _ in range(k + 1):           # at most k+1 edges
        temp = dist[:]               # COPY — prevent using >1 new edge this pass
        for u, v, w in flights:
            if dist[u] != float("inf") and dist[u] + w < temp[v]:
                temp[v] = dist[u] + w
        dist = temp

    return dist[dst] if dist[dst] < float("inf") else -1


# ----------------------------------------------------------
# Problem 2: Minimum Cost to Connect All Points  (LeetCode 1584 - Medium)
# ----------------------------------------------------------
# Points on 2D plane. Cost to connect = Manhattan distance.
# Find minimum cost to connect all points (= MST).
# Using Bellman-Ford style: build full graph + Prim's MST.
# (shown here with Prim's for completeness — see Spanning Tree pattern)
# ----------------------------------------------------------
import heapq

def min_cost_connect_points(points: List[List[int]]) -> int:
    n = len(points)
    visited = set()
    heap = [(0, 0)]   # (cost, point_index)
    total = 0

    while len(visited) < n:
        cost, i = heapq.heappop(heap)
        if i in visited:
            continue
        visited.add(i)
        total += cost
        for j in range(n):
            if j not in visited:
                dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                heapq.heappush(heap, (dist, j))

    return total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    flights = [[0,1,100],[1,2,100],[0,2,500]]
    print("Cheapest (k=1):", find_cheapest_price(3, flights, 0, 2, 1))  # 200
    print("Cheapest (k=0):", find_cheapest_price(3, flights, 0, 2, 0))  # 500

    points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
    print("Min connect:", min_cost_connect_points(points))   # 20
