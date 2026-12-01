# ============================================================
# Kruskal's Algorithm — Minimum Spanning Tree
# ============================================================
# Sort all edges by weight. Greedily add the cheapest edge
# that does NOT form a cycle (checked via Union-Find).
# Stop after V-1 edges added.
#
# Example:
#   Edges: (1,2,1),(1,3,4),(2,3,2),(2,4,5),(3,4,3)  n=4
#   Sorted: (1,2,1),(2,3,2),(3,4,3),(1,3,4),(2,4,5)
#
#   (1,2,1): 1 and 2 not connected → ADD  MST=[1-2]
#   (2,3,2): 2 and 3 not connected → ADD  MST=[1-2, 2-3]
#   (3,4,3): 3 and 4 not connected → ADD  MST=[1-2, 2-3, 3-4]  ← V-1=3 edges, done
#   Total weight = 1+2+3 = 6
#
# Time: O(E log E) for sort + O(E·α(V)) for union-find ≈ O(E log E)
# Space: O(V+E)
# ============================================================

from typing import List, Tuple


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n + 1))
        self.rank   = [0] * (n + 1)

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def kruskal_mst(n: int, edges: List[Tuple]) -> Tuple[int, List]:
    """
    n: number of vertices (1-indexed)
    edges: list of (u, v, weight)
    Returns (total_weight, mst_edges)
    """
    edges = sorted(edges, key=lambda x: x[2])   # sort by weight
    uf    = UnionFind(n)
    mst_weight = 0
    mst_edges  = []

    for u, v, w in edges:
        if uf.union(u, v):
            mst_weight += w
            mst_edges.append((u, v, w))
            if len(mst_edges) == n - 1:
                break   # MST complete

    # If mst_edges < n-1 → graph is disconnected
    if len(mst_edges) < n - 1:
        return -1, []

    return mst_weight, mst_edges


# ----------------------------------------------------------
# LeetCode 1584: Min Cost to Connect All Points
# Points on 2D plane, cost = Manhattan distance.
# Build all edges, run Kruskal's.
# ----------------------------------------------------------
def min_cost_connect_points_kruskal(points: List[List[int]]) -> int:
    n = len(points)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            dist = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
            edges.append((i, j, dist))

    edges.sort(key=lambda x: x[2])
    uf    = UnionFind(n - 1)   # 0-indexed: use n nodes
    # Re-implement with 0-indexed UF
    parent = list(range(n))
    rank   = [0] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry: return False
        if rank[rx] < rank[ry]: rx, ry = ry, rx
        parent[ry] = rx
        if rank[rx] == rank[ry]: rank[rx] += 1
        return True

    total = 0
    edges_used = 0
    for i, j, dist in edges:
        if union(i, j):
            total += dist
            edges_used += 1
            if edges_used == n - 1:
                break
    return total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    edges = [(1,2,1),(1,3,4),(2,3,2),(2,4,5),(3,4,3)]
    weight, mst = kruskal_mst(4, edges)
    print(f"MST weight: {weight}")   # 6
    print(f"MST edges:  {mst}")      # [(1,2,1),(2,3,2),(3,4,3)]

    points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
    print(f"\nMin connect points: {min_cost_connect_points_kruskal(points)}")  # 20
