# ============================================================
# Graph Types
# ============================================================
# Undirected, Directed, Weighted, DAG, Bipartite
# ============================================================

from collections import defaultdict, deque


def demo_undirected():
    """Undirected: edge (u,v) goes both ways."""
    print("=== Undirected ===")
    adj = defaultdict(list)
    for u, v in [(1,2),(1,3),(2,4)]:
        adj[u].append(v); adj[v].append(u)
    for v in sorted(adj): print(f"  {v}: {adj[v]}")


def demo_directed():
    """Directed: edge (u,v) goes only u→v."""
    print("\n=== Directed ===")
    adj = defaultdict(list)
    for u, v in [(1,2),(1,3),(2,4),(3,4)]:
        adj[u].append(v)   # one direction only
    for v in sorted(adj): print(f"  {v}: {adj[v]}")


def demo_weighted():
    """Weighted: edges carry a cost value."""
    print("\n=== Weighted ===")
    adj = defaultdict(list)
    for u, v, w in [(1,2,4),(1,3,2),(2,4,1),(3,4,5)]:
        adj[u].append((v, w)); adj[v].append((u, w))
    for v in sorted(adj): print(f"  {v}: {[(u,w) for u,w in adj[v]]}")


def demo_dag():
    """DAG: directed, no cycles — valid for topological sort."""
    print("\n=== DAG (Directed Acyclic Graph) ===")
    # Task dependencies: 5→2, 5→0, 4→0, 4→1, 2→3, 3→1
    adj = defaultdict(list)
    for u, v in [(5,2),(5,0),(4,0),(4,1),(2,3),(3,1)]:
        adj[u].append(v)
    print("  (course prereqs — valid for topological order)")
    for v in sorted(adj): print(f"  {v}: {adj[v]}")


def is_bipartite(adj: dict, vertices: list) -> bool:
    """
    Bipartite: vertices can be split into two groups,
    every edge goes between groups (2-colorable).
    Check with BFS 2-coloring.
    """
    color = {}
    for start in vertices:
        if start in color:
            continue
        queue = deque([start])
        color[start] = 0
        while queue:
            node = queue.popleft()
            for nbr in adj[node]:
                if nbr not in color:
                    color[nbr] = 1 - color[node]
                    queue.append(nbr)
                elif color[nbr] == color[node]:
                    return False   # same color neighbour → not bipartite
    return True


def demo_bipartite():
    print("\n=== Bipartite ===")
    # Bipartite: {1,3} ↔ {2,4}
    adj1 = defaultdict(list)
    for u, v in [(1,2),(1,4),(3,2),(3,4)]:
        adj1[u].append(v); adj1[v].append(u)
    print(f"  Graph 1 (bipartite):     {is_bipartite(adj1, [1,2,3,4])}")  # True

    # Not bipartite: odd cycle 1-2-3-1
    adj2 = defaultdict(list)
    for u, v in [(1,2),(2,3),(3,1)]:
        adj2[u].append(v); adj2[v].append(u)
    print(f"  Graph 2 (triangle):      {is_bipartite(adj2, [1,2,3])}")    # False


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    demo_undirected()
    demo_directed()
    demo_weighted()
    demo_dag()
    demo_bipartite()
