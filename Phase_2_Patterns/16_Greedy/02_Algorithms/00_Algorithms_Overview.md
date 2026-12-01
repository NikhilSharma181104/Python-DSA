# Standard Greedy Algorithms

Classic algorithms that use the Greedy paradigm, each provably optimal
via the **greedy choice property** and **optimal substructure**.

---

## 1. Fractional Knapsack

**Problem:** Maximise value in a knapsack of capacity W. Items can be broken.

**Strategy:** Sort by value-to-weight ratio (desc). Take the whole item if it
fits; otherwise take the remaining fraction.

```
Items: (value=60,weight=10), (value=100,weight=20), (value=120,weight=30)
Ratios: 6.0, 5.0, 4.0  →  take all of item1, all of item2, 20/30 of item3
Total value = 60 + 100 + 80 = 240
```

**Time:** O(n log n) **Space:** O(1)

---

## 2. Huffman Coding

**Problem:** Assign variable-length prefix codes to characters to minimise
total encoded length (lossless compression).

**Strategy:** Greedily build a binary tree by repeatedly merging the two
nodes with the smallest frequencies into a new parent node.

```
Chars:  a(5) b(9) c(12) d(13) e(16) f(45)
Step 1: merge a+b → 14
Step 2: merge c+d → 25
Step 3: merge 14+e → 30
Step 4: merge 25+30 → 55
Step 5: merge 55+f(45) → 100
```

**Time:** O(n log n) **Space:** O(n)

---

## 3. Dijkstra's Algorithm

**Problem:** Shortest path from a source to all vertices in a weighted graph
(non-negative weights).

**Strategy:** Greedily relax the unvisited vertex with the smallest known
distance at each step (min-heap for efficiency).

```
Start at s. dist[s]=0, all others=∞.
Each step: pop vertex u with min dist, relax its neighbours.
Greedy choice: the closest unvisited vertex cannot be improved later
               because all edge weights are non-negative.
```

**Time:** O((V + E) log V) with min-heap **Space:** O(V + E)

---

## 4. Kruskal's Algorithm (Minimum Spanning Tree)

**Problem:** Find a spanning tree of minimum total edge weight.

**Strategy:** Sort all edges by weight (asc). Add an edge if it does not
create a cycle (use Union-Find to detect cycles).

```
Edges sorted: (u,v,1),(u,v,2),(u,v,3),...
For each edge: if find(u) != find(v) → add it, union(u,v)
Stop when n-1 edges are added.
```

**Time:** O(E log E) **Space:** O(V)

---

## 5. Prim's Algorithm (Minimum Spanning Tree)

**Problem:** Same as Kruskal's, but grows the MST vertex by vertex from a
starting node.

**Strategy:** Maintain a min-heap of edges crossing the current MST boundary.
Greedily pick the cheapest crossing edge.

**Time:** O((V + E) log V) with min-heap **Space:** O(V)

---

## Comparison Table

| Algorithm           | Greedy Choice                       | Time           | Space  |
| ------------------- | ----------------------------------- | -------------- | ------ |
| Fractional Knapsack | Highest value/weight ratio first    | O(n log n)     | O(1)   |
| Huffman Coding      | Merge two lowest-frequency nodes    | O(n log n)     | O(n)   |
| Dijkstra            | Relax closest unvisited vertex      | O((V+E) log V) | O(V+E) |
| Kruskal's MST       | Cheapest edge without cycle         | O(E log E)     | O(V)   |
| Prim's MST          | Cheapest edge crossing MST boundary | O((V+E) log V) | O(V)   |

---

## Files in This Section

| File                        | Algorithm                     |
| --------------------------- | ----------------------------- |
| `01_fractional_knapsack.py` | Fractional Knapsack           |
| `02_huffman_coding.py`      | Huffman Coding (tree + codes) |
| `03_dijkstra_greedy.py`     | Dijkstra's Shortest Path      |
