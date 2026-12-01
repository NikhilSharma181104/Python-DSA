# Range Structures — Fundamentals

## What Are Range Structures?

Data structures that answer **range queries** and support **point or range
updates** efficiently. The naive approach (recompute from scratch) is O(n)
per query. Range structures reduce this to O(log n) per operation.

---

## The Core Problem

```
Given array: [1, 3, 2, 7, 9, 11, 0, 5]

Query: sum of elements from index 2 to 5?
  Naive:   2+7+9+11 = 29       O(n) per query

Update: change index 4 to 6, then re-query?
  Naive:   recompute from scratch  O(n) again

With a range structure:
  Build:  O(n)
  Query:  O(log n)
  Update: O(log n)
```

---

## The Two Structures

### Segment Tree
- A binary tree where each node stores the aggregate (sum, min, max, GCD…)
  of a contiguous subarray.
- Supports **arbitrary range queries** and **point/range updates**.
- With **Lazy Propagation**: range updates in O(log n).
- Space: O(4n) nodes.

```
Array: [1, 3, 2, 7]
Segment Tree (sum):
         13
       /     \
      4        9
    /   \    /   \
   1     3  2     7
```

### Fenwick Tree (Binary Indexed Tree / BIT)
- A compact implicit tree using bit manipulation (`i & -i`) to navigate.
- Simpler to code; supports **prefix queries** and **point updates**.
- Cannot do arbitrary range updates natively (needs two BITs for range).
- Space: O(n) — just an array.

```
Index:   1   2   3   4   5   6   7   8
BIT[i] stores sum of a specific range determined by i & (-i).
```

---

## Comparison

| Feature                  | Segment Tree          | Fenwick Tree (BIT)        |
| ------------------------ | --------------------- | ------------------------- |
| Build time               | O(n)                  | O(n log n) or O(n)        |
| Point update             | O(log n)              | O(log n)                  |
| Range query              | O(log n)              | O(log n) prefix only      |
| Range update (add k)     | O(log n) with lazy    | O(log n) with two BITs    |
| Range update + query     | O(log n) with lazy    | Complex, needs 2 BITs     |
| Code complexity          | Moderate              | Simple                    |
| Space                    | O(4n)                 | O(n)                      |
| Supports non-invertible? | Yes (min, max, GCD)   | No (only invertible ops)  |

---

## When to Use Which?

**Use Fenwick Tree when:**
- Only need prefix sums (range sum = prefix[r] - prefix[l-1])
- Only point updates
- Want simple, fast code
- Operations are invertible (sum, XOR — not min/max)

**Use Segment Tree when:**
- Need range min, max, GCD (non-invertible operations)
- Need range updates (especially with lazy propagation)
- Need to store additional info per node (e.g., count of zeros)
- Problem requires merging intervals with complex logic

---

## Problem Patterns

| Pattern | Structure | Example |
|---------|-----------|---------|
| Range sum query, point update | BIT or Seg Tree | LC 307 |
| Range min/max query | Segment Tree | LC 2407 |
| Range add + range sum query | Lazy Segment Tree | LC 1109 |
| Count inversions | BIT | Classic |
| Rank queries (order statistics) | BIT + binary search | LC 315 |
| Interval coverage, painting | Lazy Segment Tree | LC 732 |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_when_to_use.py` | Side-by-side comparison with timing benchmarks |
