# Sub-Pattern: Non-Overlapping Intervals

## Problem

Given a collection of intervals, find the **minimum number of intervals to
remove** so that the remaining intervals do not overlap.

---

## Key Insight: Complement of Activity Selection

```
min_removals = total_intervals − max_non_overlapping
```

Maximising the number of intervals we KEEP is exactly Activity Selection.
The ones we don't keep are the ones we remove.

---

## Greedy Strategy

Same as Activity Selection:

1. Sort by **end time** (ascending).
2. Greedily keep intervals that start ≥ last kept end.
3. Count kept intervals; answer = total − kept.

```
intervals = [[1,2],[2,3],[3,4],[1,3]]
Sort by end: [1,2],[1,3],[2,3],[3,4]

last_end = intervals[0][1] = 2
[1,3]: start=1 < 2  → overlap, skip (remove this)
[2,3]: start=2 >= 2 → keep, last_end=3
[3,4]: start=3 >= 3 → keep, last_end=4

kept = 3,  removals = 4 - 3 = 1  ✓
```

---

## Variation: Minimum Arrow Shots (LC 452)

Balloons = intervals. An arrow shot at position x bursts all balloons
with x_start ≤ x ≤ x_end.

Key difference from LC 435: touching balloons (end == next start) still
share an arrow. Use **strict inequality** `start > arrow_pos` for new arrow.

```
Sort by end: [1,6],[2,8],[7,12],[10,16]
Arrow at 6 bursts [1,6] and [2,8]  (2 ≤ 6 ≤ 8)
Arrow at 12 bursts [7,12] and [10,16]
Total: 2 arrows
```

---

## Variation: Merge Intervals (LC 56)

Sort by start. If current interval overlaps last merged (start ≤ last_end),
extend last_end. Otherwise start a new merged interval.

---

## Template

```python
# Minimum removals
def erase_overlap(intervals):
    intervals.sort(key=lambda x: x[1])  # sort by end
    keep, last_end = 1, intervals[0][1]
    for s, e in intervals[1:]:
        if s >= last_end:
            keep    += 1
            last_end = e
    return len(intervals) - keep

# Minimum arrows (strict: touching doesn't share)
def min_arrows(points):
    points.sort(key=lambda x: x[1])
    arrows, pos = 1, points[0][1]
    for s, e in points[1:]:
        if s > pos:          # ← strict inequality
            arrows += 1
            pos     = e
    return arrows
```

---

## Time & Space

| Problem             | Time       | Space |
| ------------------- | ---------- | ----- |
| LC 435 Min Removals | O(n log n) | O(1)  |
| LC 452 Min Arrows   | O(n log n) | O(1)  |
| LC 56 Merge         | O(n log n) | O(n)  |
| LC 57 Insert        | O(n)       | O(n)  |

---

## Files in This Sub-folder

| File                    | Content                                                         |
| ----------------------- | --------------------------------------------------------------- |
| `01_non_overlapping.py` | LC 435, LC 452, LC 56 Merge, LC 57 Insert, find-removed variant |
