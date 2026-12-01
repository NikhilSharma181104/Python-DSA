# ============================================================
# Prim's Algorithm — Minimum Spanning Tree
# ============================================================
# Grow the MST one vertex at a time from an arbitrary start.
# Min-heap always picks the cheapest edge crossing the boundary
# between "in MST" and "not yet in MST".
#
# Example:
#   Graph: 1-2(1), 1-3(4), 2-3(2), 2-4(5), 3-4(3)
#   Start at 1:
#
#   visited={1}  heap=[(1,2),(4,3)]
#   pop (1,2): add 2  heap=[(2,3),(5,4),(4,3)]
#   pop (2,3): add 3  heap=[(3,4),(5,4),(4,3-skip,visited)]
#   pop (3,4): add 4  heap=[(5,4-skip)]
#   MST weight = 1+2+3 = 6
#
# Time:  O(E log V)  — each edge pushed/popped once
# Space: O(V + E)
# ============================================================

import heapq
from collections import defaultdict
from typing import List, Tuple


def prim_mst(n: int, edges: List[Tuple]) -> Tuple[int, List]:
    """
    n: number of vertices (1-indexed)
    edges: list of (u, v, weight) — undirected
    Returns (total_weight, mst_edges)
    """
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    visited  = set()
    heap     = [(0, 1, 0)]   # (cost, node, from_node)
    mst_weight = 0
    mst_edges  = []

    while heap and len(visited) < n:
        cost, node, parent = heapq.heappop(heap)

        if node in visited:
            continue

        visited.add(node)
        mst_weight += cost
        if parent != 0:   # skip the seed edge (cost=0)
            mst_edges.append((parent, node, cost))

        for w, nbr in graph[node]:
            if nbr not in visited:
                heapq.heappush(heap, (w, nbr, node))

    if len(visited) < n:
        return -1, []   # disconnected

    return mst_weight, mst_edges


# ----------------------------------------------------------
# LeetCode 1584: Min Cost to Connect All Points — Prim's
# ----------------------------------------------------------
def min_cost_connect_points_prim(points: List[List[int]]) -> int:
    n = len(points)
    visited = set()
    heap    = [(0, 0)]   # (cost, point_index)
    total   = 0

    while len(visited) < n:
        cost, i = heapq.heappop(heap)
        if i in visited:
            continue
        visited.add(i)
        total += cost
        for j in range(n):
            if j not in visited:
                dist = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
                heapq.heappush(heap, (dist, j))

    return total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    edges = [(1,2,1),(1,3,4),(2,3,2),(2,4,5),(3,4,3)]
    weight, mst = prim_mst(4, edges)
    print(f"MST weight: {weight}")   # 6
    print(f"MST edges:  {mst}")      # [(1,2,1),(2,3,2),(3,4,3)]

    points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
    print(f"\nMin connect points: {min_cost_connect_points_prim(points)}")  # 20
