# ============================================================
# DFS — Depth First Search
# ============================================================
# Explore as deep as possible before backtracking.
# Uses recursion (implicit call stack) or explicit stack.
#
# Graph:
#   1 - 2 - 4
#   |   |
#   3 - 5
#
# DFS from 1 (one possible order):
#   visit 1 → go deep to 2 → go deep to 4 (dead end, back)
#            → go deep to 5 → go deep to 3 (back to 1, done)
#   Order: [1, 2, 4, 5, 3]
#
# Key properties:
#   - Does NOT guarantee shortest path
#   - Natural for: cycle detection, topo sort, path finding, components
#   - Uses a STACK (recursion or explicit)
#
# Time:  O(V + E)   Space: O(V) recursion stack
# ============================================================

from collections import defaultdict
from typing import List, Dict, Optional


def dfs_recursive(graph: Dict, start: int) -> List[int]:
    """Recursive DFS traversal."""
    visited = set()
    order   = []

    def dfs(node: int) -> None:
        visited.add(node)
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                dfs(neighbour)

    dfs(start)
    return order


def dfs_iterative(graph: Dict, start: int) -> List[int]:
    """Iterative DFS using explicit stack."""
    visited = set()
    stack   = [start]
    order   = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push neighbours in reverse so leftmost is processed first
        for neighbour in reversed(graph[node]):
            if neighbour not in visited:
                stack.append(neighbour)

    return order


def dfs_has_path(graph: Dict, start: int, end: int, visited: set = None) -> bool:
    """Check if a path exists from start to end."""
    if visited is None:
        visited = set()
    if start == end:
        return True
    visited.add(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            if dfs_has_path(graph, neighbour, end, visited):
                return True
    return False


def dfs_all_paths(graph: Dict, start: int, end: int) -> List[List[int]]:
    """Find all paths from start to end."""
    all_paths = []

    def dfs(node: int, path: List[int]) -> None:
        if node == end:
            all_paths.append(path[:])
            return
        for nbr in graph[node]:
            if nbr not in path:   # avoid cycles
                path.append(nbr)
                dfs(nbr, path)
                path.pop()

    dfs(start, [start])
    return all_paths


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    graph = defaultdict(list)
    for u, v in [(1,2),(1,3),(2,4),(2,5),(3,5)]:
        graph[u].append(v); graph[v].append(u)

    print("DFS recursive from 1:", dfs_recursive(graph, 1))
    print("DFS iterative from 1:", dfs_iterative(graph, 1))
    print("Path 1→4 exists:     ", dfs_has_path(graph, 1, 4))
    print("Path 1→6 exists:     ", dfs_has_path(graph, 1, 6))
    print("All paths 1→5:       ", dfs_all_paths(graph, 1, 5))
