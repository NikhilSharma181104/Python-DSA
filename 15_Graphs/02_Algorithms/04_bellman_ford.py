# ============================================================
# Bellman-Ford Algorithm
# ============================================================
# Single-source shortest path that handles NEGATIVE weights.
# Also DETECTS negative weight cycles.
#
# Why Dijkstra fails with negative weights:
#   Once a node is "finalized", Dijkstra never revisits it.
#   A negative edge discovered later could improve a finalized distance.
#
# Bellman-Ford approach:
#   Relax ALL edges V-1 times.
#   After V-1 relaxations, shortest paths (if no negative cycle) are found.
#   A Vth relaxation that still improves → negative cycle exists.
#
# Relaxation: if dist[u] + w(u,v) < dist[v]: update dist[v]
#
# Example:
#   Edges: (1,2,4), (1,3,2), (3,2,-1), (2,4,1)
#   source=1
#   After pass 1: dist={1:0, 2:4, 3:2, 4:5}
#   After pass 2: dist={1:0, 2:1, 3:2, 4:2}  ← 3→2 improved 2
#   After pass 3: no more improvements
#
# Time:  O(V * E)   Space: O(V)
# ============================================================

from typing import List, Tuple, Dict, Optional


def bellman_ford(
    vertices: int,
    edges: List[Tuple[int, int, int]],   # (u, v, weight)
    source: int
) -> Tuple[Optional[Dict], bool]:
    """
    Returns:
        (dist, has_negative_cycle)
        dist is None if negative cycle reachable from source.
    """
    dist = {v: float("inf") for v in range(1, vertices + 1)}
    dist[source] = 0
    prev = {v: None for v in range(1, vertices + 1)}

    # Relax all edges V-1 times
    for _ in range(vertices - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break   # early termination — converged

    # Vth pass: check for negative cycle
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None, True   # negative cycle detected

    return dist, False


def reconstruct_path(prev: Dict, source: int, target: int) -> Optional[List[int]]:
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path if path[0] == source else None


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    # Graph with negative edge
    edges = [(1,2,4),(1,3,2),(3,2,-1),(2,4,1)]
    dist, neg_cycle = bellman_ford(4, edges, source=1)
    print(f"Negative cycle: {neg_cycle}")
    print("Shortest distances from 1:")
    for node, d in sorted(dist.items()):
        print(f"  to {node}: {d}")
    # 1:0, 2:1 (via 3→2), 3:2, 4:2

    print()

    # Graph WITH negative cycle: 2→3→4→2 with total weight -1
    neg_edges = [(1,2,1),(2,3,1),(3,4,-3),(4,2,1)]
    _, neg_cycle2 = bellman_ford(4, neg_edges, source=1)
    print(f"Negative cycle detected: {neg_cycle2}")   # True
