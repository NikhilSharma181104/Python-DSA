# Pattern 4: Shortest Path

## What is it?

Find the minimum-cost path between vertices.
Algorithm choice depends on graph properties.

```
Weighted graph:
    1 --4-- 2
    |       |
    2       1
    |       |
    3 --1-- 4

Shortest 1→4:
  Direct:    1→2→4 = 4+1 = 5
  Via 3:     1→3→4 = 2+1 = 3  ← shorter
```

---

## Which Algorithm to Use

| Condition                           | Algorithm      | Time       |
| ----------------------------------- | -------------- | ---------- |
| Unweighted graph (or weight=1)      | BFS            | O(V+E)     |
| Non-negative weights, single source | Dijkstra       | O(E log V) |
| Negative weights, single source     | Bellman-Ford   | O(V·E)     |
| All pairs shortest paths            | Floyd-Warshall | O(V³)      |
| DAG (any weights)                   | Topo sort + DP | O(V+E)     |

---

## Dijkstra's Core Idea

```
Greedily pick the unvisited node with the smallest known distance.
Relax its outgoing edges. Repeat.
Min-heap makes "pick smallest" O(log V).

dist = {source: 0, others: ∞}
heap = [(0, source)]

while heap:
    d, u = heappop(heap)
    if d > dist[u]: continue   # stale entry
    for v, w in graph[u]:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            heappush(heap, (dist[v], v))
```

---

## Bellman-Ford Core Idea

```
Relax every edge V-1 times.
A Vth relaxation that improves → negative cycle.

for _ in range(V - 1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
```

---

## Files in This Section

| File                      | Problem                                                |
| ------------------------- | ------------------------------------------------------ |
| `01_dijkstra_problems.py` | Network Delay Time (LC 743), Cheapest Flights (LC 787) |
| `02_bellman_problems.py`  | Cheapest Flights within K Stops (LC 787)               |
