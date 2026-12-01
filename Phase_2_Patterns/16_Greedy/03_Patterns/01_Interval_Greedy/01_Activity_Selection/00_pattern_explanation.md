# Sub-Pattern: Activity Selection — Maximum Non-Overlapping Intervals

## Problem

Given activities with start and finish times, select the **maximum number**
of activities that a single person can perform (no two overlap).

---

## Greedy Strategy

1. **Sort** activities by **finish time** (ascending).
2. Always pick the activity that **ends earliest** among those compatible
   with the last selected activity.
3. An activity is compatible if its start time ≥ last selected finish time.

```
activities = [[1,4],[3,5],[0,6],[5,7],[3,9],[5,9],[6,10],[8,11],[8,12],[2,14],[12,16]]
Sort by end: (1,4),(3,5),(0,6),(5,7),(3,9),(5,9),(6,10),(8,11),(8,12),(2,14),(12,16)

last_end = -∞
 (1,4)  → 1 >= -∞ : SELECT  last_end=4
 (3,5)  → 3 <  4  : skip
 (0,6)  → 0 <  4  : skip
 (5,7)  → 5 >= 4  : SELECT  last_end=7
 (3,9)  → 3 <  7  : skip
 (5,9)  → 5 <  7  : skip
 (6,10) → 6 <  7  : skip
 (8,11) → 8 >= 7  : SELECT  last_end=11
 (8,12) → 8 <  11 : skip
 (2,14) → 2 <  11 : skip
(12,16) →12 >= 11 : SELECT  last_end=16
Result: 4 activities
```

---

## Why Finish Time (not start time or duration)?

**Exchange argument proof:**
Suppose an optimal solution O uses activity A instead of the greedy choice G
(where G finishes earlier than A). Replacing A with G:

- Does not conflict with any earlier selected activity (G starts no sooner than A).
- Finishes no later than A, so cannot conflict with any later activity either.
- Therefore O' = (O – A) ∪ G is also optimal.

By induction, the greedy sequence is always optimal.

---

## Template

```python
def activity_selection(intervals):
    intervals.sort(key=lambda x: x[1])   # ← sort by END TIME
    count, last_end = 0, float('-inf')
    for start, end in intervals:
        if start >= last_end:             # non-overlapping
            count   += 1
            last_end = end
    return count
```

---

## Time & Space

| Operation | Complexity |
| --------- | ---------- |
| Sorting   | O(n log n) |
| Scan      | O(n)       |
| Space     | O(1)       |

---

## Related LeetCode Problems

| #    | Problem                                       | Difficulty |
| ---- | --------------------------------------------- | ---------- |
| 435  | Non-Overlapping Intervals                     | Medium     |
| 646  | Maximum Length of Pair Chain                  | Medium     |
| 1353 | Maximum Number of Events That Can Be Attended | Medium     |

---

## Files in This Sub-folder

| File                       | Content                                                 |
| -------------------------- | ------------------------------------------------------- |
| `01_activity_selection.py` | Activity selection, LC 435, LC 646, index-based variant |
