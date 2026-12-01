# Pattern 2: Level-wise Processing (BFS)

## What is it?

Queue se graph/grid ke nodes ko level-by-level process karo.
Har level ke saare nodes pehle process hote hain, phir unke neighbors.

```
Graph BFS from node 1:
  Level 0: [1]
  Level 1: [2, 3]      (neighbors of 1)
  Level 2: [4, 5, 6]   (neighbors of 2,3)

  Queue state:
    Start:  [1]
    Pop 1, push 2,3: [2, 3]
    Pop 2, push 4,5: [3, 4, 5]
    Pop 3, push 6:   [4, 5, 6]
```

---

## When to Use?

- "Shortest path in unweighted graph"
- "Minimum steps to reach target"
- "Multi-source BFS (start from multiple nodes)"
- "Level-by-level processing"
- "Distance from multiple sources simultaneously"

> Note: BFS on trees is covered in the Trees topic (future). Here we cover graph/grid BFS only.

---

## Template: Single-Source BFS

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        process(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

## Template: Multi-Source BFS

```python
# All sources enqueued at level 0
queue = deque(all_sources)
dist = {src: 0 for src in all_sources}

while queue:
    node = queue.popleft()
    for neighbor in graph[node]:
        if neighbor not in dist:
            dist[neighbor] = dist[node] + 1
            queue.append(neighbor)
```

---

## Time & Space

- Time: O(V + E) — V vertices, E edges
- Space: O(V) — visited set + queue

---

## Problems in This Folder

| File                     | Problem                        | Difficulty |
| ------------------------ | ------------------------------ | ---------- |
| `01_bfs_simulation.py`   | BFS on adjacency list graph    | Easy       |
| `02_multi_source_bfs.py` | 01 Matrix — nearest 0 (LC 542) | Medium     |
