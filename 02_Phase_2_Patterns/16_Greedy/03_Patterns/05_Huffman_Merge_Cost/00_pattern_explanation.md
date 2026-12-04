# Pattern 5: Huffman / Merge Cost Pattern

## What is it?

Problems where you repeatedly **merge two elements** and pay a cost equal
to their combined value. The merged result re-enters the pool for future
merges. Goal: minimise total merge cost.

The unifying greedy insight:

> **Always merge the two smallest elements first.**
> Larger elements accumulate cost with every merge they participate in,
> so involving them fewer times (by merging small things first) minimises
> total cost.

---

## Why Merge Smallest First?

Consider ropes [4, 3, 2, 6]:

**Greedy (smallest first):**

```
[4, 3, 2, 6]
  Merge 2+3=5, cost=5   → [4, 5, 6]
  Merge 4+5=9, cost=9   → [9, 6]
  Merge 9+6=15, cost=15 → [15]
  Total cost = 5+9+15 = 29
```

**Wrong order (largest first):**

```
[4, 3, 2, 6]
  Merge 4+6=10, cost=10 → [3, 2, 10]
  Merge 3+10=13, cost=13→ [2, 13]
  Merge 2+13=15, cost=15→ [15]
  Total cost = 10+13+15 = 38  ← much worse
```

The greedy saves 9 units of cost here.

---

## Data Structure: Min-Heap

A min-heap efficiently gives us the two smallest elements at each step.

```python
import heapq
heapq.heapify(elements)          # O(n)
total = 0
while len(elements) > 1:
    a = heapq.heappop(elements)  # smallest
    b = heapq.heappop(elements)  # second smallest
    cost = a + b
    total += cost
    heapq.heappush(elements, cost)
return total
```

**Time:** O(n log n) **Space:** O(n)

---

## Problems in This Pattern

### 1. Minimum Cost to Connect Ropes / Sticks (GFG / LC 1167)

Identical to the example above.

### 2. Huffman Encoding (02_Algorithms/02_huffman_coding.py)

Building the Huffman tree IS this pattern — each merge cost is the sum
of two frequencies. See `02_Algorithms/02_huffman_coding.py` for the full
tree construction and code-generation.

### 3. LC 502: IPO — Choose Projects to Maximise Capital

Two heaps: a min-heap of projects by capital requirement, and a max-heap
of profits for projects you can currently afford. Greedy: at each step,
unlock all affordable projects, then pick the most profitable one.

---

## Template

```python
import heapq

def min_merge_cost(elements):
    heapq.heapify(elements)
    total = 0
    while len(elements) > 1:
        a = heapq.heappop(elements)
        b = heapq.heappop(elements)
        total += a + b
        heapq.heappush(elements, a + b)
    return total
```

---

## Time & Space

| Problem                | Time       | Space |
| ---------------------- | ---------- | ----- |
| Connect Ropes / Sticks | O(n log n) | O(n)  |
| Huffman Tree Build     | O(n log n) | O(n)  |
| IPO (LC 502)           | O(k log n) | O(n)  |

---

## Files in This Section

| File                     | Content                                       |
| ------------------------ | --------------------------------------------- |
| `01_merge_cost.py`       | Connect ropes, LC 1167 sticks, LC 502 IPO     |
| `02_huffman_encoding.py` | Huffman tree, codes, encode/decode round-trip |
