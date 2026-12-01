# ============================================================
# Floyd-Warshall Algorithm — All-Pairs Shortest Path
# ============================================================
# Find shortest paths between EVERY pair of vertices.
# Works with negative weights (but not negative cycles).
#
# Core idea — dynamic programming:
#   dist[i][j] = shortest path from i to j
#   For each intermediate vertex k:
#     dist[i][j] = min(dist[i][j],  dist[i][k] + dist[k][j])
#   "Can I go i → k → j cheaper than i → j directly?"
#
# Graph (4 vertices, 0-indexed):
#   0→1 (w=3),  0→3 (w=7),  1→0 (w=8),
#   1→2 (w=2),  2→0 (w=5),  2→3 (w=1),  3→0 (w=2)
#
# After k=2 (via vertex 2): 0→3 improves: 0→1→2→3 = 3+2+1 = 6 < 7
#
# Detect negative cycle: if dist[i][i] < 0 → negative cycle through i
#
# Time:  O(V³)    Space: O(V²)
# ============================================================

from typing import List
import math


INF = math.inf


def floyd_warshall(n: int, edges: List) -> List[List[float]]:
    """
    n: number of vertices (0-indexed: 0 to n-1)
    edges: list of (u, v, weight)
    Returns dist[n][n] — all-pairs shortest distances.
    """
    # Initialize distance matrix
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0   # distance to self is 0

    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)   # handle parallel edges

    # Core: try every vertex as intermediate
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def has_negative_cycle(dist: List[List[float]]) -> bool:
    """If any dist[i][i] < 0, a negative cycle passes through i."""
    return any(dist[i][i] < 0 for i in range(len(dist)))


def print_matrix(dist: List[List[float]]) -> None:
    n = len(dist)
    header = "     " + "  ".join(f"{j:5}" for j in range(n))
    print(header)
    for i in range(n):
        row = "  ".join(f"{'INF':5}" if d == INF else f"{d:5.0f}" for d in dist[i])
        print(f"  {i}: {row}")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    n = 4
    edges = [(0,1,3),(0,3,7),(1,0,8),(1,2,2),(2,0,5),(2,3,1),(3,0,2)]

    dist = floyd_warshall(n, edges)
    print("All-pairs shortest distances:")
    print_matrix(dist)
    print(f"\nNegative cycle: {has_negative_cycle(dist)}")

    # Specific queries
    print(f"\nShortest 0→3: {dist[0][3]}")   # 6  (0→1→2→3)
    print(f"Shortest 3→1: {dist[3][1]}")     # 5  (3→0→1)
