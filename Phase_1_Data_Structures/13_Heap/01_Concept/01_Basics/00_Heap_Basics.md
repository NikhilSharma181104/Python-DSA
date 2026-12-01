# Heap Basics

## Files in This Section

| File                    | Topic                                            |
| ----------------------- | ------------------------------------------------ |
| `01_what_is_heap.py`    | Heap property, min/max heap, Python's heapq      |
| `02_heap_operations.py` | Push, pop, heapify — with manual implementation  |
| `03_custom_heap.py`     | Heap with tuples, custom objects, max-heap trick |

---

## 1. What is a Heap?

A **complete binary tree** that satisfies the **heap property**:

```
Max-Heap:                Min-Heap:
       9                       1
      / \                     / \
     7   8                   3   2
    / \ / \                 / \ / \
   4  5 6  3               7  4 6  5

Parent >= children        Parent <= children
```

- **Complete binary tree** — all levels filled left to right (no gaps)
- **Max-Heap** — parent is always ≥ its children → root is the maximum
- **Min-Heap** — parent is always ≤ its children → root is the minimum

---

## 2. Heap as an Array

The complete binary tree maps perfectly to an array — no pointers needed:

```
Index:   0   1   2   3   4   5   6
Array:  [9,  7,  8,  4,  5,  6,  3]

         9         ← index 0
        / \
       7   8       ← index 1, 2
      / \ / \
     4  5 6  3     ← index 3, 4, 5, 6
```

| Relationship | Formula        |
| ------------ | -------------- |
| Left child   | `2*i + 1`      |
| Right child  | `2*i + 2`      |
| Parent       | `(i - 1) // 2` |

---

## 3. Core Operations & Complexity

| Operation        | How                           | Time     |
| ---------------- | ----------------------------- | -------- |
| `heappush(h, x)` | Add x, sift up                | O(log n) |
| `heappop(h)`     | Remove min, sift down         | O(log n) |
| `heapify(arr)`   | Build heap from list in-place | O(n)     |
| `h[0]`           | Peek at min without removing  | O(1)     |
| Search           | No fast path — scan all       | O(n)     |

Why `heapify` is O(n) and not O(n log n) — most nodes are near the bottom
and do very little sifting work.

---

## 4. Python's `heapq` — Min-Heap Only

```python
import heapq

h = []
heapq.heappush(h, 5)
heapq.heappush(h, 2)
heapq.heappush(h, 8)
print(h[0])              # 2 — peek min
print(heapq.heappop(h))  # 2 — pop min

# Build heap from existing list
arr = [5, 3, 8, 1, 9]
heapq.heapify(arr)       # O(n) in-place
```

**Max-heap trick** — negate values:

```python
# Push -val, pop and negate back
heapq.heappush(h, -9)
max_val = -heapq.heappop(h)   # 9
```

---

## 5. Heap vs Sorted Array vs BST

| Structure      | Insert   | Get min/max | Delete min/max | Search   |
| -------------- | -------- | ----------- | -------------- | -------- |
| Heap           | O(log n) | O(1)        | O(log n)       | O(n)     |
| Sorted Array   | O(n)     | O(1)        | O(n)           | O(log n) |
| BST (balanced) | O(log n) | O(log n)    | O(log n)       | O(log n) |

Use a heap when you **repeatedly need the min or max** but don't need full sorting.
