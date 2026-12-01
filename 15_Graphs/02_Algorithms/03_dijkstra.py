# ============================================================
# Dijkstra's Algorithm — Single Source Shortest Path
# ============================================================
# Find shortest path from one source to all other vertices.
# ONLY works with NON-NEGATIVE edge weights.
#
# Graph (weighted, directed):
#   1 →2 (w=4),  1→3 (w=2),  2→4 (w=1),  3→2 (w=1),  3→4 (w=5)
#
# From source=1:
#   dist = {1:0, 2:∞, 3:∞, 4:∞}
#   heap = [(0,1)]
#
#   Pop (0,1): relax 1→2 (d=4), 1→3 (d=2)
#   heap = [(2,3),(4,2)]
#   dist = {1:0, 2:4, 3:2, 4:∞}
#
#   Pop (2,3): relax 3→2 (d=3 < 4, update!), 3→4 (d=7)
#   dist = {1:0, 2:3, 3:2, 4:7}
#
#   Pop (3,2): relax 2→4 (d=4 < 7, update!)
#   dist = {1:0, 2:3, 3:2, 4:4}
#
#   Pop (4,4): no better paths
#   Final: {1:0, 2:3, 3:2, 4:4}
#
# Key: min-heap always picks the closest unvisited vertex next.
#
# Time:  O(E log V)   Space: O(V + E)
# ============================================================

import heapq
from collections import defaultdict
from typing import Dict, List, Tuple, Optional


def dijkstra(graph: Dict, source: int) -> Tuple[Dict, Dict]:
    """
    Returns:
        dist: {node: shortest_distance_from_source}
        prev: {node: previous_node_on_shortest_path}
    """
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    prev = {node: None for node in graph}

    # (distance, node)
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)

        # Stale entry — we already found a shorter path
        if d > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v]  = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def reconstruct_path(prev: Dict, source: int, target: int) -> Optional[List[int]]:
    """Reconstruct the shortest path from source to target using prev map."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    if path[0] == source:
        return path
    return None   # no path


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    graph = defaultdict(list)
    edges = [(1,2,4),(1,3,2),(2,4,1),(3,2,1),(3,4,5)]
    for u, v, w in edges:
        graph[u].append((v, w))
        # Add all nodes (including destinations) to graph keys
        if v not in graph:
            graph[v] = []

    dist, prev = dijkstra(graph, source=1)
    print("Shortest distances from 1:")
    for node, d in sorted(dist.items()):
        path = reconstruct_path(prev, 1, node)
        print(f"  to {node}: dist={d}, path={path}")
    # to 1: 0,  to 2: 3 (1→3→2),  to 3: 2,  to 4: 4 (1→3→2→4)
