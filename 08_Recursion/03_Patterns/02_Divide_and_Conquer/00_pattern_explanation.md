# Divide & Conquer

## What is Divide & Conquer?

Split the problem into **independent subproblems**, solve each recursively,
then **combine** the results.

```
              solve(array)
             /             \
    solve(left half)   solve(right half)    ← DIVIDE
         |                  |
      sorted_L           sorted_R           ← CONQUER
             \             /
            merge(L, R)                     ← COMBINE
```

Unlike backtracking, subproblems are **independent** — no undo needed.

---

## The Three Steps

1. **Divide** — split the problem into smaller subproblems
2. **Conquer** — solve each subproblem recursively (base case when trivial)
3. **Combine** — merge the subproblem results into the final answer

---

## Files in This Section

| File                       | Topic                                         |
| -------------------------- | --------------------------------------------- |
| `01_merge_sort_pattern.py` | Canonical D&C — split, sort, merge            |
| `02_quick_select.py`       | Kth largest/smallest in O(n) average          |
| `03_count_inversions.py`   | Count pairs (i,j) where i<j but arr[i]>arr[j] |

---

## Master Theorem (quick reference)

For recurrences of the form `T(n) = a·T(n/b) + O(n^d)`:

| Condition    | Result         | Example                               |
| ------------ | -------------- | ------------------------------------- |
| d > log_b(a) | O(n^d)         | —                                     |
| d = log_b(a) | O(n^d · log n) | Merge sort: 2T(n/2)+O(n) → O(n log n) |
| d < log_b(a) | O(n^log_b(a))  | —                                     |

---

## D&C vs Backtracking

| Aspect         | Divide & Conquer            | Backtracking                |
| -------------- | --------------------------- | --------------------------- |
| Subproblems    | Independent                 | Dependent (share state)     |
| Undo needed?   | No                          | Yes (unchoose)              |
| Overlap?       | Sometimes (use memoization) | No (explored once per path) |
| Typical output | One answer (sorted, count…) | All valid solutions         |
| Examples       | Merge sort, Quick select    | Permutations, N-Queens      |
