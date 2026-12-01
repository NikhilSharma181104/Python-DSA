# Heap Algorithms Overview

Classic heap-based algorithms worth knowing by name.

---

## Files in This Section

| File              | Algorithm | Key Idea                                      |
| ----------------- | --------- | --------------------------------------------- |
| `01_heap_sort.py` | Heap Sort | Build max-heap, repeatedly extract max        |
| `02_two_heaps.py` | Two Heaps | Max-heap (left) + min-heap (right) for median |

---

## Summary

| Algorithm | Time                             | Space | Notes                        |
| --------- | -------------------------------- | ----- | ---------------------------- |
| Heap Sort | O(n log n)                       | O(1)  | In-place, not stable         |
| Two Heaps | O(log n) per insert, O(1) median | O(n)  | Classic sliding median trick |

---

## Why These Are "Algorithms" (not patterns)

- **Heap Sort** — a named sorting algorithm built on the heap structure
- **Two Heaps** — a named technique that splits a stream into two halves
  to maintain the median in O(log n); used as a building block in harder problems
