# Pattern 3: K-Way Merge

## What is it?

Merge **K sorted lists** (or arrays) into one sorted output efficiently.
A min-heap tracks the current smallest element across all K lists.

```
3 sorted lists:
  list0: [1, 4, 7]
  list1: [2, 5, 8]
  list2: [3, 6, 9]

Initial heap (one element from each list):
  heap = [(1,0,0), (2,1,0), (3,2,0)]
         (val, list_idx, elem_idx)

Step 1: pop (1,0,0) → output 1, push next from list0: (4,0,1)
  heap = [(2,1,0), (3,2,0), (4,0,1)]
Step 2: pop (2,1,0) → output 2, push (5,1,1)
  ...continues...
Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

---

## The Template

```python
import heapq

def k_way_merge(lists):
    result = []
    heap = []

    # Seed heap with the first element from each list
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))  # (value, list_idx, elem_idx)

    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)
        result.append(val)

        next_idx = elem_idx + 1
        if next_idx < len(lists[list_idx]):
            next_val = lists[list_idx][next_idx]
            heapq.heappush(heap, (next_val, list_idx, next_idx))

    return result
```

---

## When to Use

| Signal in problem                                  | Pattern     |
| -------------------------------------------------- | ----------- |
| Merge K sorted arrays/lists                        | K-way merge |
| Find smallest range covering elements from K lists | K-way merge |
| Sort a nearly-sorted array (each elem ≤ k away)    | K-way merge |
| External sort (files too large for memory)         | K-way merge |

---

## Time & Space

| Step                                      | Time           |
| ----------------------------------------- | -------------- |
| Initial heap                              | O(k)           |
| n total elements, each pushed/popped once | O(n log k)     |
| **Total**                                 | **O(n log k)** |
| Space                                     | O(k) heap      |

K-way merge is O(n log k) vs O(n log n) for sorting everything — much faster when k << n.

---

## Files in This Section

| File                               | Problem                                  |
| ---------------------------------- | ---------------------------------------- |
| `01_merge_k_sorted_lists.py`       | Merge K Sorted Lists (LC 23)             |
| `02_kth_smallest_sorted_matrix.py` | Kth Smallest in Sorted Matrix (LC 378)   |
| `03_smallest_range_k_lists.py`     | Smallest Range Covering K Lists (LC 632) |
