# ============================================================
# BFS — Breadth First Search
# ============================================================
# Explore a graph level by level using a queue.
# Visits ALL nodes at distance d before any node at d+1.
#
# Graph:
#   1 - 2 - 4
#   |   |
#   3 - 5
#
# BFS from 1:
#   Level 0: [1]
#   Level 1: [2, 3]       ← neighbours of 1
#   Level 2: [4, 5]       ← neighbours of 2 and 3 (not yet visited)
#
# Key properties:
#   - Guarantees shortest path (fewest edges) in unweighted graphs
#   - Uses a QUEUE (FIFO)
#   - Must track visited to avoid infinite loops in cycles
#
# Time:  O(V + E)   Space: O(V)
# ============================================================

from collections import defaultdict, deque
from typing import List, Dict, Optional


def bfs(graph: Dict, start: int) -> List[int]:
    """Return BFS traversal order from start."""
    visited = {start}
    queue   = deque([start])
    order   = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return order


def bfs_levels(graph: Dict, start: int) -> List[List[int]]:
    """Return nodes grouped by level (distance from start)."""
    visited = {start}
    queue   = deque([start])
    levels  = []

    while queue:
        level_size = len(queue)
        level = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node)
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        levels.append(level)

    return levels


def bfs_shortest_path(graph: Dict, start: int, end: int) -> Optional[List[int]]:
    """Return shortest path (fewest edges) from start to end, or None."""
    visited = {start}
    queue   = deque([[start]])   # queue of paths

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == end:
            return path

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None   # no path exists


def bfs_all_components(graph: Dict) -> List[List[int]]:
    """BFS on disconnected graph — find all connected components."""
    visited    = set()
    components = []

    for node in graph:
        if node not in visited:
            component = []
            queue = deque([node])
            visited.add(node)
            while queue:
                v = queue.popleft()
                component.append(v)
                for nbr in graph[v]:
                    if nbr not in visited:
                        visited.add(nbr)
                        queue.append(nbr)
            components.append(component)

    return components


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    graph = defaultdict(list)
    for u, v in [(1,2),(1,3),(2,4),(2,5),(3,5)]:
        graph[u].append(v); graph[v].append(u)

    print("BFS order from 1:   ", bfs(graph, 1))
    print("BFS levels from 1:  ", bfs_levels(graph, 1))
    print("Shortest 1→5:       ", bfs_shortest_path(graph, 1, 5))
    print("Shortest 1→4:       ", bfs_shortest_path(graph, 1, 4))

    # Disconnected graph
    disc = defaultdict(list)
    for u, v in [(1,2),(3,4)]:
        disc[u].append(v); disc[v].append(u)
    print("Components:         ", bfs_all_components(disc))
