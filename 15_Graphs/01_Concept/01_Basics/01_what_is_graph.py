# ============================================================
# What is a Graph?
# ============================================================
# Vertices (nodes) connected by edges.
# Built and inspected using adjacency list representation.
# ============================================================

from collections import defaultdict
from typing import List, Dict


class Graph:
    """Undirected / directed graph using adjacency list."""

    def __init__(self, directed: bool = False):
        self.adj = defaultdict(list)
        self.directed = directed

    def add_edge(self, u: int, v: int, weight: int = 1) -> None:
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def add_vertex(self, v: int) -> None:
        if v not in self.adj:
            self.adj[v] = []

    def neighbours(self, v: int) -> List[tuple]:
        return self.adj[v]

    def vertices(self) -> List[int]:
        return list(self.adj.keys())

    def in_degree(self, v: int) -> int:
        """Only meaningful for directed graphs."""
        return sum(1 for u in self.adj for (nbr, _) in self.adj[u] if nbr == v)

    def out_degree(self, v: int) -> int:
        return len(self.adj[v])

    def __repr__(self) -> str:
        lines = [f"{'Directed' if self.directed else 'Undirected'} Graph:"]
        for v in sorted(self.adj):
            nbrs = [str(u) if w == 1 else f"{u}(w={w})" for u, w in self.adj[v]]
            lines.append(f"  {v} → [{', '.join(nbrs)}]")
        return "\n".join(lines)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Undirected Graph ===")
    g = Graph(directed=False)
    for u, v in [(1,2),(1,3),(2,4),(2,5),(3,5)]:
        g.add_edge(u, v)
    print(g)

    print("\n=== Directed Weighted Graph ===")
    dg = Graph(directed=True)
    dg.add_edge(1, 2, weight=4)
    dg.add_edge(1, 3, weight=2)
    dg.add_edge(2, 4, weight=1)
    dg.add_edge(3, 4, weight=5)
    print(dg)
    print(f"\n  in_degree(4)  = {dg.in_degree(4)}")   # 2
    print(f"  out_degree(1) = {dg.out_degree(1)}")    # 2
