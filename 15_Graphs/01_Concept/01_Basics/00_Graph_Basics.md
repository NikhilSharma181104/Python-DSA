# Graph Basics

## Files in This Section

| File                          | Topic                                               |
| ----------------------------- | --------------------------------------------------- |
| `01_what_is_graph.py`         | Graph terminology, representations, building graphs |
| `02_graph_representations.py` | Adjacency list, matrix, edge list — trade-offs      |
| `03_graph_types.py`           | Directed, undirected, weighted, DAG, bipartite      |

---

## 1. What is a Graph?

A set of **nodes (vertices)** connected by **edges**.

```
Undirected Graph:          Directed Graph (DAG):
  1 - 2 - 4                  1 → 2 → 4
  |   |                      ↓   ↓
  3 - 5                      3 → 5
```

---

## 2. Terminology

| Term          | Definition                                           |
| ------------- | ---------------------------------------------------- |
| Vertex / Node | A point in the graph                                 |
| Edge          | A connection between two vertices                    |
| Directed      | Edges have direction (one-way)                       |
| Undirected    | Edges have no direction (two-way)                    |
| Weighted      | Edges have a cost/weight                             |
| Degree        | Number of edges at a vertex                          |
| In-degree     | Directed: edges coming IN to a vertex                |
| Out-degree    | Directed: edges going OUT from a vertex              |
| Path          | Sequence of vertices connected by edges              |
| Cycle         | Path that starts and ends at the same vertex         |
| DAG           | Directed Acyclic Graph — directed, no cycles         |
| Connected     | Every vertex reachable from every other (undirected) |
| Component     | A maximal connected subgraph                         |

---

## 3. Representations

### Adjacency List (most common)

```python
graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 5],
    4: [2],
    5: [2, 3]
}
```

- Space: O(V + E)
- Check edge: O(degree)
- Best for sparse graphs (most real-world graphs)

### Adjacency Matrix

```python
# 0-indexed, 5 vertices
matrix = [
    [0, 1, 1, 0, 0],   # vertex 0
    [1, 0, 0, 1, 1],   # vertex 1
    ...
]
```

- Space: O(V²)
- Check edge: O(1)
- Best for dense graphs or when frequent edge lookups needed

### Edge List

```python
edges = [(1,2), (1,3), (2,4), (2,5), (3,5)]
```

- Space: O(E)
- Used in Kruskal's (sort edges by weight)

---

## 4. Time Complexity

| Operation        | Adj List  | Adj Matrix |
| ---------------- | --------- | ---------- |
| Add vertex       | O(1)      | O(V²)      |
| Add edge         | O(1)      | O(1)       |
| Remove edge      | O(degree) | O(1)       |
| Check edge (u,v) | O(degree) | O(1)       |
| Get neighbours   | O(degree) | O(V)       |
| Space            | O(V+E)    | O(V²)      |
| BFS / DFS        | O(V+E)    | O(V²)      |

---

## 5. Graph vs Tree

| Aspect       | Tree                      | Graph                         |
| ------------ | ------------------------- | ----------------------------- |
| Cycles       | No cycles                 | May have cycles               |
| Root         | Has one root              | No root concept               |
| Parent       | Every node has one parent | Nodes can have multiple edges |
| Connectivity | Always connected          | May be disconnected           |
| Edges        | Exactly V-1 edges         | 0 to V\*(V-1) edges           |
