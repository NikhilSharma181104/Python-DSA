# Pattern 1: Graph Traversal — BFS & DFS

## What is it?

Systematically visit every reachable vertex from a starting node.
Two strategies — BFS (level by level) and DFS (deep first).

```
Graph:         BFS from 1:          DFS from 1:
1 - 2 - 4      Level 0: [1]          1 → 2 → 4 (back)
|   |          Level 1: [2,3]              → 5 (back)
3 - 5          Level 2: [4,5]        → 3 → 5 (back)
               Order: 1,2,3,4,5      Order: 1,2,4,5,3
```

---

## BFS vs DFS — When to Use Which

| Need                               | Use    |
| ---------------------------------- | ------ |
| Shortest path (unweighted)         | BFS    |
| Minimum steps / hops               | BFS    |
| Detect if path exists              | DFS    |
| All paths / explore all options    | DFS    |
| Cycle detection                    | DFS    |
| Topological sort                   | DFS    |
| Level-order / grouping by distance | BFS    |
| Connected components               | Either |

---

## Templates

### BFS Template

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        # process node
        for nbr in graph[node]:
            if nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
```

### DFS Template

```python
def dfs(graph, node, visited):
    visited.add(node)
    # process node
    for nbr in graph[node]:
        if nbr not in visited:
            dfs(graph, nbr, visited)
```

---

## Files in This Section

| File                 | Topic                              |
| -------------------- | ---------------------------------- |
| `01_bfs_problems.py` | Number of Islands, Rotting Oranges |
| `02_dfs_problems.py` | Flood Fill, Clone Graph, Path Sum  |
