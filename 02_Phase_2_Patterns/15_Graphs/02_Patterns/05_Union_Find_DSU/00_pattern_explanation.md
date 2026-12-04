# Pattern 6: Union-Find (DSU) — Detect Cycle in Undirected Graph

## What is it?

**Disjoint Set Union (DSU)** tracks which nodes belong to the same
connected component. Supports near-O(1) merge and lookup.

```
Initially: {0} {1} {2} {3} {4}   ← 5 separate components

union(0,1) → {0,1} {2} {3} {4}
union(1,2) → {0,1,2} {3} {4}
union(3,4) → {0,1,2} {3,4}

find(0) == find(2)?  Yes → same component
find(0) == find(3)?  No  → different components
```

---

## Cycle Detection

For each edge (u, v):

- `find(u) == find(v)` → u and v already connected → adding this edge creates a cycle

```
Edges: (0,1),(1,2),(2,0)
Process (0,1): union → OK
Process (1,2): union → OK
Process (2,0): find(2)==find(0) → CYCLE!
```

---

## Two Key Optimisations

```python
def find(x):                         # Path Compression
    if parent[x] != x:
        parent[x] = find(parent[x])  # flatten: all nodes point to root
    return parent[x]

def union(x, y):                     # Union by Rank
    rx, ry = find(x), find(y)
    if rx == ry: return False
    if rank[rx] < rank[ry]: rx, ry = ry, rx
    parent[ry] = rx                  # attach smaller under larger
    if rank[rx] == rank[ry]: rank[rx] += 1
    return True
```

Combined: amortised O(α(n)) ≈ O(1) per operation.

---

## When to Use DSU vs DFS for Cycle Detection

| Situation                              | Use           |
| -------------------------------------- | ------------- |
| Directed graph                         | DFS (3-color) |
| Undirected graph, online edge addition | DSU           |
| Undirected graph, static edges         | Either        |
| Also need MST (Kruskal's)              | DSU           |

---

## Files in This Section

| File                            | Problem                       |
| ------------------------------- | ----------------------------- |
| `01_dsu_cycle_redundant.py`     | Redundant Connection (LC 684) |
| `02_dsu_accounts_merge.py`      | Accounts Merge (LC 721)       |
| `03_dsu_number_of_provinces.py` | Number of Provinces (LC 547)  |
