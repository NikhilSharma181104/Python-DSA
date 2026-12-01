# Pattern 1: Interval Greedy

## What is it?

Problems involving intervals `[start, end]` where you need to select, remove,
cover, or count intervals based on overlap.

The single core insight across all variants:

> **Sort by end time** → always process the interval that finishes earliest
> → leaves maximum room for future intervals.

---

## Three Sub-Patterns

### 1. Activity Selection — Maximum Non-Overlapping Intervals

Select the **maximum number** of non-overlapping intervals.

```
intervals = [[1,4],[3,5],[0,6],[5,7],[8,11],[12,16]]
Sort by end: (1,4),(3,5),(0,6),(5,7),(8,11),(12,16)

last_end = -∞
(1,4)  → 1 >= -∞ : SELECT  last_end=4
(3,5)  → 3 <  4  : skip
(0,6)  → 0 <  4  : skip
(5,7)  → 5 >= 4  : SELECT  last_end=7
(8,11) → 8 >= 7  : SELECT  last_end=11
(12,16)→12 >= 11 : SELECT  last_end=16
Result: 4 selected
```

### 2. Non-Overlapping Removals — Minimum Intervals to Remove

```
min_removals = total − max_non_overlapping
```

Sort by end, greedily keep as many non-overlapping intervals as possible.
The unkept intervals are the answer.

**Key detail:** LC 435 uses `start >= last_end` (touching is NOT overlapping).
LC 452 (arrows) uses `start > arrow_pos` (touching shares an arrow — strict).

### 3. Coverage — Minimum Intervals to Cover a Range

Sort by start. Greedy jump: from current position, pick the interval that
extends furthest right. Jump to its end. Repeat until range covered.

```
Cover [1,10] with [[1,5],[3,7],[6,10]]:
  pos=1: best end from [1,5],[3,7]=7 → jump, count=1
  pos=7: best end from [6,10]=10 → jump, count=2
  done in 2 intervals
```

---

## Template

```python
# Core: activity selection / minimum removals
def interval_greedy(intervals):
    intervals.sort(key=lambda x: x[1])   # ← sort by END TIME
    count, last_end = 0, float('-inf')
    for start, end in intervals:
        if start >= last_end:            # non-overlapping
            count   += 1
            last_end = end
    return count   # for removals: return len(intervals) - count

# Coverage: min intervals to cover [start, end]
def min_to_cover(intervals, start, end):
    intervals.sort(key=lambda x: x[0])
    count, current, i = 0, start, 0
    while current < end:
        furthest = current
        while i < len(intervals) and intervals[i][0] <= current:
            furthest = max(furthest, intervals[i][1]); i += 1
        if furthest == current: return -1
        count += 1; current = furthest
    return count
```

---

## Why Sort by End Time?

By choosing the interval that ends earliest, we leave the most remaining
time for future intervals. Provable by **exchange argument**: if we chose
any other interval instead, we'd end later and have strictly less room for
what follows.

---

## Time & Space

| Problem                  | Time       | Space |
| ------------------------ | ---------- | ----- |
| Activity Selection       | O(n log n) | O(1)  |
| Non-Overlapping Removals | O(n log n) | O(1)  |
| Min Arrow Shots (LC 452) | O(n log n) | O(1)  |
| Merge Intervals (LC 56)  | O(n log n) | O(n)  |
| Insert Interval (LC 57)  | O(n)       | O(n)  |
| Cover a Range            | O(n log n) | O(1)  |

---

## Files in This Section

| File / Folder                   | Content                                             |
| ------------------------------- | --------------------------------------------------- |
| `01_activity_selection.py`      | Max activities, LC 435, LC 646, index variant       |
| `02_min_removals.py`            | LC 435 & LC 452 side-by-side + key `>=` vs `>` note |
| `01_Activity_Selection/`        | Sub-folder: deep dive + pattern explanation         |
| `02_Non_overlapping_Intervals/` | LC 435, LC 452, LC 56 Merge, LC 57 Insert           |
| `03_Minimum_Removals/`          | LC 1288, cover-range, LC 1326 taps                  |
