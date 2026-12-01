# Sub-Pattern: Deadline-Based Scheduling

## Problem

Given n jobs, each with a **profit** and a **deadline** (unit: time slots,
1-indexed). Every job takes exactly **1 unit of time**. You can do at most
one job per slot. Maximise total profit.

---

## Greedy Strategy

1. Sort jobs by **profit descending** — highest-value jobs scheduled first.
2. For each job, place it in the **latest available slot ≤ its deadline**.
   (Using the latest slot preserves earlier slots for tighter-deadline jobs.)
3. If no free slot exists ≤ deadline, skip the job.

```
Jobs: [('a',100,d=2), ('b',19,d=1), ('c',27,d=2), ('d',25,d=1), ('e',15,d=3)]
Sort by profit desc: a(100,2), c(27,2), d(25,1), b(19,1), e(15,3)

Slots: [_, _, _]   (indices 1..3)
  'a'(d=2): try slot 2 → free → place    [_, a, _]   profit=100
  'c'(d=2): try slot 2 → taken, try 1 →  [c, a, _]   profit=127
  'd'(d=1): try slot 1 → taken → skip
  'b'(d=1): try slot 1 → taken → skip
  'e'(d=3): try slot 3 → free → place    [c, a, e]   profit=142
Result: jobs [c, a, e], total profit = 142
```

---

## Why Latest Available Slot?

By placing a job in the **latest** free slot ≤ its deadline, we preserve
earlier time slots for jobs with tighter deadlines. If we placed greedily
in the first available slot, a future job with an early deadline might find
no slot even though one existed.

**Exchange argument:** If any optimal solution places job X in an earlier
slot than the greedy choice, we can swap without reducing profit.

---

## Two Implementations

### Naive O(n²)

For each job (sorted by profit desc), scan from `deadline` down to `1`
to find the latest free slot.

### Union-Find O(n log n)

Each slot `x` points to the next free slot ≤ x.
`find(deadline)` → latest free slot in O(α(n)) amortised.
After using a slot, `union(slot, slot-1)` so future `find` skips it.

```python
# Union-Find slot structure
parent = list(range(max_deadline + 1))

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])   # path compression
    return parent[x]

def use_slot(x):
    parent[x] = find(x - 1)           # point to next free slot below

# Scheduling loop
for job_id, profit, deadline in sorted_jobs:
    slot = find(deadline)
    if slot > 0:
        use_slot(slot)
        total += profit
```

---

## Time & Space

| Approach         | Time       | Space |
| ---------------- | ---------- | ----- |
| Naive            | O(n²)      | O(n)  |
| Union-Find (DSU) | O(n log n) | O(n)  |

---

## Related LeetCode Problems

| #    | Problem                                 | Difficulty |
| ---- | --------------------------------------- | ---------- |
| —    | Job Sequencing with Deadlines (classic) | —          |
| 1235 | Maximum Profit in Job Scheduling        | Hard       |

---

## Files in This Sub-folder

| File                   | Content                                   |
| ---------------------- | ----------------------------------------- |
| `01_job_sequencing.py` | Naive O(n²) implementation with Job class |
