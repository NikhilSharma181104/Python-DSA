# ============================================================
# Union-Find (Disjoint Set Union — DSU)
# ============================================================
# Track which elements belong to the same connected component.
# Two key operations:
#   find(x)    — which component does x belong to? (returns root)
#   union(x,y) — merge the components containing x and y
#
# Two optimisations:
#   Path compression — flatten tree during find → O(α(n)) ≈ O(1)
#   Union by rank    — attach smaller tree under larger → balanced
#
# Path compression example:
#   Before:  1 → 2 → 3 → 4 (root)
#   find(1): 1 → 4  (all nodes point directly to root)
#   After:   1 → 4,  2 → 4,  3 → 4
#
# Used in:
#   - Detect cycle in undirected graph
#   - Count connected components
#   - Kruskal's MST algorithm
#
# Time:  O(α(n)) per operation ≈ O(1)   Space: O(n)
# ============================================================

from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))   # parent[i] = i (each is its own root)
        self.rank   = [0] * n          # rank (approximate height)
        self.components = n            # number of distinct components

    def find(self, x: int) -> int:
        """Return root of x's component. Path compression applied."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # compress path
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Merge x and y's components.
        Returns True if they were in different components (new merge).
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False   # already connected

        # Union by rank: attach smaller under larger
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


# ----------------------------------------------------------
# Use case 1: Detect cycle in undirected graph
# ----------------------------------------------------------
def has_cycle(n: int, edges: List) -> bool:
    """
    For each edge (u,v): if u and v already in same component → cycle!
    """
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):   # merge failed → already connected → cycle
            return True
    return False


# ----------------------------------------------------------
# Use case 2: Count connected components
# ----------------------------------------------------------
def count_components(n: int, edges: List) -> int:
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Union-Find operations ===")
    uf = UnionFind(6)
    unions = [(0,1),(1,2),(3,4)]
    for u, v in unions:
        uf.union(u, v)
        print(f"  union({u},{v}) → components={uf.components}")

    print(f"\n  connected(0,2): {uf.connected(0,2)}")   # True
    print(f"  connected(0,3): {uf.connected(0,3)}")   # False

    print("\n=== Cycle detection ===")
    # No cycle: 0-1-2-3 (path)
    print(f"  0-1,1-2,2-3 has cycle: {has_cycle(4, [(0,1),(1,2),(2,3)])}")        # False
    # Cycle: 0-1-2-0
    print(f"  0-1,1-2,2-0 has cycle: {has_cycle(3, [(0,1),(1,2),(2,0)])}")        # True

    print("\n=== Connected components ===")
    print(f"  components: {count_components(6, [(0,1),(1,2),(3,4)])}")  # 3: {0,1,2},{3,4},{5}
