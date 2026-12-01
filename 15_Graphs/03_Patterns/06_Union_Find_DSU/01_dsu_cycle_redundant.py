# ============================================================
# DSU: Redundant Connection  (LeetCode 684 - Medium)
# ============================================================
# Undirected graph with n nodes and n edges (one extra edge
# forms a cycle). Return the redundant edge that can be removed
# to make the graph a valid tree.
#
# Process edges one by one.
# The first edge where both endpoints are ALREADY connected
# (same component) is the redundant edge.
#
# Time: O(n·α(n)) ≈ O(n)   Space: O(n)
# ============================================================

from typing import List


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
            return False   # already connected — this edge is redundant
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    uf = UnionFind(len(edges))
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


# ----------------------------------------------------------
# Variant: Redundant Connection II  (LC 685 - Hard)
# Directed graph — three cases to handle
# ----------------------------------------------------------
def find_redundant_directed(edges: List[List[int]]) -> List[int]:
    n = len(edges)
    parent_node = [0] * (n + 1)   # parent_node[v] = u means u→v

    # Case 1: Find if any node has two parents
    cand1 = cand2 = None
    for u, v in edges:
        if parent_node[v] == 0:
            parent_node[v] = u
        else:
            cand1 = [parent_node[v], v]   # first edge to v
            cand2 = [u, v]                # second edge to v (the candidate)

    # Try removing cand2 first; if no cycle, cand2 is answer
    # If cycle still exists, cand1 is the answer
    uf = UnionFind(n)

    for u, v in edges:
        if [u, v] == cand2:
            continue   # skip cand2
        if not uf.union(u, v):
            # Cycle found without cand2 → cand1 must be removed
            return cand1 if cand1 else [u, v]

    return cand2 if cand2 else []


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(find_redundant_connection([[1,2],[1,3],[2,3]]))    # [2,3]
    print(find_redundant_connection([[1,2],[2,3],[3,4],[1,4],[1,5]]))  # [1,4]
