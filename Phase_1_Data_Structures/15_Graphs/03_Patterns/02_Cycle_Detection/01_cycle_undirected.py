# ============================================================
# Cycle Detection — Undirected Graph
# ============================================================
# Two approaches: DFS with parent tracking, Union-Find
# ============================================================

from collections import defaultdict
from typing import Dict, List


# ----------------------------------------------------------
# Approach 1: DFS — check if we visit an already-visited
# node that is NOT our direct parent
# ----------------------------------------------------------
def has_cycle_dfs(graph: Dict, n: int) -> bool:
    visited = set()

    def dfs(node: int, parent: int) -> bool:
        visited.add(node)
        for nbr in graph[node]:
            if nbr not in visited:
                if dfs(nbr, node):
                    return True
            elif nbr != parent:   # visited + not parent → back edge → cycle
                return True
        return False

    # Handle disconnected graphs
    for node in range(n):
        if node not in visited:
            if dfs(node, -1):
                return True
    return False


# ----------------------------------------------------------
# Approach 2: Union-Find
# For each edge (u,v): if already connected → cycle
# ----------------------------------------------------------
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank   = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def has_cycle_uf(n: int, edges: List) -> bool:
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):
            return True   # already in same component → cycle
    return False


# ----------------------------------------------------------
# LeetCode 684: Redundant Connection
# Find the edge that, if removed, makes the graph a tree.
# The redundant edge is the one that forms a cycle.
# ----------------------------------------------------------
def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    n = len(edges)
    uf = UnionFind(n + 1)
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    # Graph with cycle: 0-1-2-0
    g1 = defaultdict(list)
    for u, v in [(0,1),(1,2),(2,0)]: g1[u].append(v); g1[v].append(u)
    print(f"Cycle (0-1-2-0) DFS: {has_cycle_dfs(g1, 3)}")    # True
    print(f"Cycle (0-1-2-0)  UF: {has_cycle_uf(3, [(0,1),(1,2),(2,0)])}")  # True

    # Graph without cycle: 0-1-2
    g2 = defaultdict(list)
    for u, v in [(0,1),(1,2)]: g2[u].append(v); g2[v].append(u)
    print(f"No cycle (0-1-2) DFS: {has_cycle_dfs(g2, 3)}")   # False

    print(f"\nRedundant connection: {find_redundant_connection([[1,2],[1,3],[2,3]])}")  # [2,3]
