# Pattern 5: Minimum Spanning Tree (MST)

## What is it?

A **spanning tree** connects all V vertices using exactly V-1 edges with no cycles.
A **Minimum Spanning Tree** does this with the **minimum total edge weight**.

```
Weighted graph:          MST (total weight = 7):
    1 --1-- 2                1 --1-- 2
    |  \    |                        |
    4    3  2                        2
    |      \|                        |
    3 --5-- 4                3      4
                             |
                           (3--3 edge)   wait...

Edges sorted: (1,2,1),(1,3,3),(2,4,2),(1,4,3),(3,4,5)
MST picks:    (1,2,1),(2,4,2),(1,3,3)  total=6
```

---

## Two Algorithms

### Kruskal's — sort edges, use Union-Find

1. Sort all edges by weight
2. For each edge (u, v, w): if u and v not yet connected → add edge to MST
3. Stop when V-1 edges added

Best when: edge list is available, sparse graph.

### Prim's — grow from one node, use min-heap

1. Start from any node with cost 0
2. Min-heap gives the cheapest edge crossing the "frontier"
3. Add cheapest node not yet in MST, update neighbour costs

Best when: adjacency list available, dense graph.

---

## Templates

### Kruskal's

```python
edges.sort(key=lambda x: x[2])   # sort by weight
uf = UnionFind(n)
for u, v, w in edges:
    if uf.union(u, v):            # different components
        mst_weight += w
        mst_edges.append((u,v,w))
        if len(mst_edges) == n-1: break
```

### Prim's

```python
visited = set()
heap = [(0, start)]
while heap:
    cost, node = heappop(heap)
    if node in visited: continue
    visited.add(node)
    total += cost
    for nbr, w in graph[node]:
        if nbr not in visited:
            heappush(heap, (w, nbr))
```

---

## Time & Space

| Algorithm | Time       | Space  | Notes                   |
| --------- | ---------- | ------ | ----------------------- |
| Kruskal's | O(E log E) | O(V)   | Dominated by edge sort  |
| Prim's    | O(E log V) | O(V+E) | Better for dense graphs |

---

## Files in This Section

| File            | Topic                                        |
| --------------- | -------------------------------------------- |
| `01_kruskal.py` | Kruskal's with Union-Find — Min Cost Connect |
| `02_prims.py`   | Prim's with min-heap — Min Spanning Tree     |
