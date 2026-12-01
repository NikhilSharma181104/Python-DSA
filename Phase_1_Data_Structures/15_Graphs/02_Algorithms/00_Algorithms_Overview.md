# Graph Algorithms Overview

Core named algorithms that every graph pattern builds on.

---

## Files in This Section

| File                   | Algorithm        | Key Idea                                      |
| ---------------------- | ---------------- | --------------------------------------------- |
| `01_bfs.py`            | BFS              | Level-order traversal using a queue           |
| `02_dfs.py`            | DFS              | Depth-first traversal using recursion/stack   |
| [`Phase_2_Patterns/15_Graphs/01_Algorithms/01_dijkstra.py`](../../../Phase_2_Patterns/15_Graphs/01_Algorithms/01_dijkstra.py)       | Dijkstra's       | Shortest path, non-negative weights, min-heap |
| [`Phase_2_Patterns/15_Graphs/01_Algorithms/02_bellman_ford.py`](../../../Phase_2_Patterns/15_Graphs/01_Algorithms/02_bellman_ford.py)   | Bellman-Ford     | Shortest path, handles negative weights       |
| [`Phase_2_Patterns/15_Graphs/01_Algorithms/03_floyd_warshall.py`](../../../Phase_2_Patterns/15_Graphs/01_Algorithms/03_floyd_warshall.py) | Floyd-Warshall   | All-pairs shortest path, O(V³)                |
| [`Phase_2_Patterns/15_Graphs/01_Algorithms/04_union_find.py`](../../../Phase_2_Patterns/15_Graphs/01_Algorithms/04_union_find.py)     | Union-Find (DSU) | Detect cycle, connected components, MST       |

---

## Summary

| Algorithm      | Time         | Space | Use Case                              |
| -------------- | ------------ | ----- | ------------------------------------- |
| BFS            | O(V+E)       | O(V)  | Shortest path (unweighted), levels    |
| DFS            | O(V+E)       | O(V)  | Cycle detection, topo sort, paths     |
| Dijkstra       | O(E log V)   | O(V)  | Shortest path, non-negative weights   |
| Bellman-Ford   | O(V·E)       | O(V)  | Shortest path, negative weights/cycle |
| Floyd-Warshall | O(V³)        | O(V²) | All-pairs shortest paths              |
| Union-Find     | O(α(V))≈O(1) | O(V)  | Connectivity, cycle detect, Kruskal   |
