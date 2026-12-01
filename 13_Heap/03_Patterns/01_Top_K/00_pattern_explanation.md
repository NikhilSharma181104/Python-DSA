# Pattern 1: Top K / Kth Element / K Closest Points

## What is it?

Find the **K largest**, **K smallest**, **Kth element**, or **K closest points**
from a collection — without fully sorting it.

```
nums = [3, 1, 5, 12, 2, 11],  k = 3

Brute force: sort → O(n log n),  take last 3
Heap trick:  maintain a min-heap of size k → O(n log k)

Min-heap of size k tracks the k largest seen so far:
  push 3  → [3]
  push 1  → [1, 3]
  push 5  → [1, 3, 5]     ← size k=3 reached
  push 12 → heap full: 12 > min(1), pop 1, push 12 → [3, 12, 5]
  push 2  → 2 < min(3), skip
  push 11 → 11 > min(3), pop 3, push 11 → [5, 12, 11]
  Answer: [5, 11, 12]  (the 3 largest)
```

---

## The Template

```python
import heapq

def top_k_largest(nums, k):
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)   # remove smallest of the k+1
    return min_heap   # contains k largest
```

**For K smallest**: use a max-heap (negate values), keep size k, same logic.

---

## When to Use

| Signal in problem             | Pattern                  |
| ----------------------------- | ------------------------ |
| "top K", "K largest/smallest" | Min/max heap size k      |
| "Kth largest/smallest"        | Same — return heap[0]    |
| "K closest points to origin"  | Heap by distance         |
| Large n, only need K results  | O(n log k) >> O(n log n) |

---

## Time & Space

| Approach    | Time       | Space |
| ----------- | ---------- | ----- |
| Sort        | O(n log n) | O(1)  |
| Heap size k | O(n log k) | O(k)  |
| QuickSelect | O(n) avg   | O(1)  |

Heap is preferred when k << n and/or data is streaming.

---

## Files in This Section

| File                     | Problem                               |
| ------------------------ | ------------------------------------- |
| `01_kth_largest.py`      | Kth Largest Element in Array (LC 215) |
| `02_top_k_frequent.py`   | Top K Frequent Elements (LC 347)      |
| `03_k_closest_points.py` | K Closest Points to Origin (LC 973)   |
