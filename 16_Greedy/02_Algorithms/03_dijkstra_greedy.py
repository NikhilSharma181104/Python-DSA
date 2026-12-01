# ============================================================
# Dijkstra's Algorithm — Single-Source Shortest Path (Greedy)
# ============================================================
# Find the shortest distance from a source vertex to all other
# vertices in a weighted graph with NON-NEGATIVE edge weights.
#
# Greedy strategy: always relax the unvisited vertex that has
# the smallest known distance so far (min-heap / priority queue).
#
# Why greedy works: because all weights are >= 0, the first time
# a vertex is popped from the min-heap its distance is final —
# no future path through unvisited vertices can be shorter.
# (This fails with negative weights → use Bellman-Ford instead.)
#
# Example graph (adjacency list with weights):
#   0 --(4)--> 1
#   0 --(1)--> 2
#   2 --(2)--> 1
#   1 --(1)--> 3
#   2 --(5)--> 3
#
# Source=0:
#   dist = [0, ∞, ∞, ∞]
#   Pop (0,0): relax 1→4, 2→1
#   Pop (1,2): relax 1→min(4,1+2)=3, 3→6
#   Pop (3,1): already processed 1? no, relax 3→3+1=4? wait dist[1]=3
#   Pop (3,1): relax 3→min(6,3+1)=4
#   Pop (4,3): finalize dist[3]=4
#   dist = [0, 3, 1, 4]
#
# Time: O((V + E) log V) with min-heap
# Space: O(V + E)
# ============================================================

import heapq
from collections import defaultdict
from typing import Dict, List, Tuple


Graph = Dict[int, List[Tuple[int, int]]]   # vertex → [(neighbour, weight)]


def dijkstra(graph: Graph, source: int, num_vertices: int) -> List[int]:
    """
    Return shortest distances from `source` to all vertices.
    dist[v] = shortest distance from source to v (inf if unreachable).
    """
    INF  = float("inf")
    dist = [INF] * num_vertices
    dist[source] = 0

    # Min-heap: (distance, vertex)
    heap: List[Tuple[float, int]] = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)

        # Skip stale entries (we may push the same vertex multiple times)
        if d > dist[u]:
            continue

        for v, weight in graph.get(u, []):
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(heap, (new_dist, v))

    return dist


def dijkstra_with_path(graph: Graph, source: int,
                        num_vertices: int) -> Tuple[List[int], List[int]]:
    """
    Return (dist, prev) where prev[v] is the predecessor of v on
    the shortest path from source. Reconstruct path via prev.
    """
    INF  = float("inf")
    dist = [INF] * num_vertices
    prev = [-1]  * num_vertices
    dist[source] = 0

    heap: List[Tuple[float, int]] = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, weight in graph.get(u, []):
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def reconstruct_path(prev: List[int], source: int, target: int) -> List[int]:
    """Reconstruct the shortest path from source to target using prev array."""
    path = []
    node = target
    while node != -1:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path if path[0] == source else []   # empty if target unreachable


# ----------------------------------------------------------
# Helper to build graph from edge list
# ----------------------------------------------------------
def build_graph(edges: List[Tuple[int, int, int]],
                directed: bool = True) -> Graph:
    """Build adjacency list from list of (u, v, weight) tuples."""
    graph: Graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        if not directed:
            graph[v].append((u, w))
    return dict(graph)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Dijkstra — Basic Example ===")
    edges = [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)]
    g     = build_graph(edges, directed=True)
    dist  = dijkstra(g, source=0, num_vertices=4)
    print(f"  dist from 0: {dist}")
    assert dist == [0, 3, 1, 4], f"Expected [0,3,1,4], got {dist}"
    print("  ✓ Correct\n")

    print("=== Dijkstra — With Path Reconstruction ===")
    dist2, prev = dijkstra_with_path(g, source=0, num_vertices=4)
    for target in range(4):
        path = reconstruct_path(prev, 0, target)
        print(f"  0 → {target}: dist={dist2[target]}, path={path}")

    print("\n=== Undirected Graph ===")
    edges3 = [(0,1,10),(0,2,3),(1,2,1),(1,3,2),(2,3,8),(3,4,7)]
    g3     = build_graph(edges3, directed=False)
    dist3  = dijkstra(g3, source=0, num_vertices=5)
    print(f"  dist from 0: {dist3}")   # [0, 4, 3, 6, 13]

    print("\n=== Unreachable Vertex ===")
    edges4 = [(0,1,5)]
    g4     = build_graph(edges4)
    dist4  = dijkstra(g4, source=0, num_vertices=3)
    print(f"  dist from 0 in 3-vertex graph: {dist4}")
    print(f"  vertex 2 reachable: {dist4[2] != float('inf')}")

    print("\n=== LeetCode 743 — Network Delay Time ===")
    # Find the time until ALL nodes receive a signal from k.
    # Answer = max(dist) if all reachable, else -1.
    def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u - 1].append((v - 1, w))
        d = dijkstra(dict(graph), k - 1, n)
        ans = max(d)
        return ans if ans != float("inf") else -1

    times = [[2,1,1],[2,3,1],[3,4,1]]
    print(f"  times={times}, n=4, k=2 → {network_delay_time(times,4,2)}")
    assert network_delay_time(times,4,2) == 2
    print("  ✓ Correct")
