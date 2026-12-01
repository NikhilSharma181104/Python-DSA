# ============================================================
# Redundant Connection  (LeetCode 684 - Medium)
# ============================================================
# Return the last edge that creates a cycle.
# Union-Find: first edge where both endpoints already connected.
# See 03_Patterns/06_Union_Find_DSU/01_dsu_cycle_redundant.py
# Time: O(n·α(n)) ≈ O(n)   Space: O(n)
# ============================================================

from typing import List


def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    parent = list(range(len(edges) + 1))
    rank   = [0] * (len(edges) + 1)

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y) -> bool:
        rx, ry = find(x), find(y)
        if rx == ry: return False
        if rank[rx] < rank[ry]: rx, ry = ry, rx
        parent[ry] = rx
        if rank[rx] == rank[ry]: rank[rx] += 1
        return True

    for u, v in edges:
        if not union(u, v):
            return [u, v]
    return []


if __name__ == "__main__":
    print(find_redundant_connection([[1,2],[1,3],[2,3]]))              # [2,3]
    print(find_redundant_connection([[1,2],[2,3],[3,4],[1,4],[1,5]])) # [1,4]
