# Pattern 3: Topological Sort

## What is it?

A linear ordering of vertices in a **DAG** such that for every
directed edge u → v, vertex u comes **before** v.

```
DAG (course dependencies):
  5 → 2 → 3 → 1
  5 → 0
  4 → 0
  4 → 1

Valid topological orders: [4,5,2,0,3,1]  or  [5,4,2,0,3,1]
```

Only valid for **Directed Acyclic Graphs** — a cycle means no valid ordering exists.

---

## Two Algorithms

### 1. Kahn's Algorithm (BFS / In-degree)

- Count in-degrees of all nodes
- Start with all nodes of in-degree 0 (nothing depends on them)
- BFS: pop from queue → add to result → decrement in-degree of neighbours
  → push neighbour if its in-degree hits 0
- If result length < V → cycle detected (some nodes never reached 0 in-degree)

```
In-degrees: {0:2, 1:2, 2:1, 3:1, 4:0, 5:0}
Queue start: [4, 5]
Pop 4 → decrement 0(→1), 1(→1) → queue=[5]
Pop 5 → decrement 2(→0), 0(→0) → queue=[2,0]
Pop 2 → decrement 3(→0) → queue=[0,3]
...
```

### 2. DFS-based Topo Sort

- Run DFS on all nodes
- After ALL neighbours of a node are processed → push node to stack
- Reverse the stack → topological order

---

## Templates

### Kahn's (BFS)

```python
from collections import deque

def topo_kahn(graph, n):
    in_degree = [0] * n
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1
    queue = deque(v for v in range(n) if in_degree[v] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nbr in graph[node]:
            in_degree[nbr] -= 1
            if in_degree[nbr] == 0:
                queue.append(nbr)
    return order if len(order) == n else []  # [] = cycle
```

### DFS-based

```python
def topo_dfs(graph, n):
    visited = set()
    stack = []
    def dfs(node):
        visited.add(node)
        for nbr in graph[node]:
            if nbr not in visited:
                dfs(nbr)
        stack.append(node)   # push AFTER all descendants
    for node in range(n):
        if node not in visited:
            dfs(node)
    return stack[::-1]
```

---

## Files in This Section

| File             | Topic                                     |
| ---------------- | ----------------------------------------- |
| `01_kahns.py`    | Kahn's BFS in-degree — Course Schedule II |
| `02_dfs_topo.py` | DFS post-order stack — Alien Dictionary   |
