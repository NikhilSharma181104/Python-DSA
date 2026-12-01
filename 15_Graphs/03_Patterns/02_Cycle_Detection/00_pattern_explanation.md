# Pattern 2: Cycle Detection

## What is it?

Detect whether a graph contains a cycle.
The approach differs for directed vs undirected graphs.

---

## Undirected Graph

A cycle exists if DFS visits a node that is already visited
AND is not the direct parent.

```
Graph: 1 - 2 - 3 - 1   ← cycle
DFS from 1: visit 1 → 2 → 3 → see 1 (visited, not parent 2) → CYCLE
```

**OR** use Union-Find: if union(u,v) returns False → already connected → cycle.

---

## Directed Graph

An undirected cycle check is NOT enough for directed graphs.
Edge A→B and B→A individually don't form a directed cycle unless
there's also a path from B back to A.

Use **DFS with 3 colors**:

- `WHITE (0)` — not visited
- `GRAY  (1)` — currently in the DFS call stack (in progress)
- `BLACK (2)` — fully processed

A back edge (visiting a GRAY node) → cycle in directed graph.

```
Directed: 1→2→3→1  (cycle)
DFS: 1(gray) → 2(gray) → 3(gray) → visit 1 (GRAY!) → CYCLE
```

---

## Templates

### Undirected — DFS

```python
def has_cycle_undirected(graph, node, visited, parent):
    visited.add(node)
    for nbr in graph[node]:
        if nbr not in visited:
            if has_cycle_undirected(graph, nbr, visited, node):
                return True
        elif nbr != parent:   # visited but not parent → back edge → cycle
            return True
    return False
```

### Directed — 3-color DFS

```python
WHITE, GRAY, BLACK = 0, 1, 2

def has_cycle_directed(graph, node, color):
    color[node] = GRAY
    for nbr in graph[node]:
        if color[nbr] == GRAY:    # back edge
            return True
        if color[nbr] == WHITE:
            if has_cycle_directed(graph, nbr, color):
                return True
    color[node] = BLACK
    return False
```

---

## Files in This Section

| File                     | Topic                                     |
| ------------------------ | ----------------------------------------- |
| `01_cycle_undirected.py` | Undirected: DFS parent-check + Union-Find |
| `02_cycle_directed.py`   | Directed: 3-color DFS (Course Schedule)   |
