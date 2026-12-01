# ============================================================
# Graph Representations
# ============================================================
# Three ways to store a graph — trade-offs in space/time.
#
# Graph used throughout:
#   Vertices: 0,1,2,3,4
#   Edges:    0-1, 0-2, 1-3, 2-3, 3-4
# ============================================================

from collections import defaultdict


# ----------------------------------------------------------
# 1. Adjacency List  — O(V+E) space, best for sparse graphs
# ----------------------------------------------------------
def adjacency_list_demo():
    print("=== Adjacency List ===")
    # Undirected
    adj = defaultdict(list)
    edges = [(0,1),(0,2),(1,3),(2,3),(3,4)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    for v in sorted(adj):
        print(f"  {v}: {adj[v]}")

    print(f"\n  Check edge (0,1): {1 in adj[0]}")   # O(degree)
    print(f"  Neighbours of 3:  {adj[3]}")


# ----------------------------------------------------------
# 2. Adjacency Matrix  — O(V²) space, O(1) edge lookup
# ----------------------------------------------------------
def adjacency_matrix_demo():
    print("\n=== Adjacency Matrix ===")
    V = 5
    matrix = [[0] * V for _ in range(V)]
    edges = [(0,1),(0,2),(1,3),(2,3),(3,4)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1   # undirected

    print("     0  1  2  3  4")
    for i, row in enumerate(matrix):
        print(f"  {i}: {row}")

    print(f"\n  Check edge (0,1): {bool(matrix[0][1])}")   # O(1)
    print(f"  Neighbours of 3:  {[j for j,val in enumerate(matrix[3]) if val]}")


# ----------------------------------------------------------
# 3. Edge List  — O(E) space, used in Kruskal's MST
# ----------------------------------------------------------
def edge_list_demo():
    print("\n=== Edge List ===")
    # (weight, u, v) — sorted by weight for Kruskal's
    edges = [(1,0,1),(2,0,2),(1,1,3),(3,2,3),(4,3,4)]
    edges.sort()   # sort by weight
    for w, u, v in edges:
        print(f"  {u} --{w}-- {v}")


# ----------------------------------------------------------
# 4. When to use which
# ----------------------------------------------------------
def comparison():
    print("\n=== When to Use ===")
    print("""
  Adjacency List  → Default choice. Sparse graphs (social networks, maps)
  Adjacency Matrix→ Dense graphs, frequent edge existence checks, Floyd-Warshall
  Edge List       → Kruskal's MST algorithm (need sorted edges)
    """)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    adjacency_list_demo()
    adjacency_matrix_demo()
    edge_list_demo()
    comparison()
