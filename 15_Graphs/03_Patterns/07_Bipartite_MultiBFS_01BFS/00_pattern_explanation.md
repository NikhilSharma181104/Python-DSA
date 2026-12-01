# Pattern 7: Bipartite / Multi-source BFS / 0-1 BFS

## Three related BFS techniques

---

## 7a. Bipartite Check

A graph is **bipartite** if its vertices can be split into two groups
such that every edge goes between groups (no edge within a group).
Equivalent to: **2-colorable** — no odd-length cycles.

```
Bipartite:           Not bipartite (odd cycle):
1 - 2                    1
|   |                  /   \
3 - 4                2 --- 3
Groups: {1,4},{2,3}  Triangle — can't 2-color
```

BFS/DFS 2-coloring:

- Color start node 0
- Color every neighbour with 1 - current_color
- If neighbour already has the SAME color → not bipartite

---

## 7b. Multi-source BFS

Start BFS from **multiple source nodes simultaneously**.
Used when you want the shortest distance from **any** source to each node.

```
Grid with multiple rotten oranges (sources):
  2 1 1          Start queue with ALL 2s at time=0
  0 1 1    →     BFS spreads outward from all sources at once
  1 0 1          Result: min time for each fresh orange
```

Template: seed the queue with ALL sources before the BFS loop starts.

```python
queue = deque()
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == SOURCE:
            queue.append((r, c, 0))   # all sources at time 0
# then standard BFS
```

---

## 7c. 0-1 BFS

Shortest path when edge weights are **only 0 or 1**.
Use a **deque** instead of a heap — O(V+E) instead of O(E log V).

- Weight 0 edge → push to FRONT of deque (free move)
- Weight 1 edge → push to BACK of deque (costs 1)

```python
from collections import deque

dist = [inf] * n
dist[src] = 0
dq = deque([src])

while dq:
    node = dq.popleft()
    for nbr, w in graph[node]:
        if dist[node] + w < dist[nbr]:
            dist[nbr] = dist[node] + w
            if w == 0:
                dq.appendleft(nbr)   # free — front
            else:
                dq.append(nbr)       # cost 1 — back
```

---

## Files in This Section

| File                    | Topic                                           |
| ----------------------- | ----------------------------------------------- |
| `01_bipartite.py`       | Is Graph Bipartite? (LC 785)                    |
| `02_multisource_bfs.py` | Walls and Gates (LC 286), 01 Matrix (LC 542)    |
| `03_zero_one_bfs.py`    | Minimum Cost to Make Array Equal (0-1 BFS demo) |
