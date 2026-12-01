# Sub-Pattern: Minimum Removals / Coverage Problems

## Overview

Problems where we need to **remove, cover, or count** intervals to satisfy
a constraint — usually "cover a range" or "eliminate overlaps".

Three distinct flavours:

---

## Flavour A: Remove to Eliminate Overlaps (LC 435)

Direct complement of Activity Selection.

```
min_removals = total − max_non_overlapping
```

Sort by end; greedily keep as many non-overlapping as possible.

---

## Flavour B: Remove Covered Intervals (LC 1288)

An interval [a,b] is **covered** by [c,d] if c ≤ a and b ≤ d.
Count intervals **not** covered by any other.

```
Sort by start ASC, end DESC (longer first on same start).
Track max_end seen. If current end ≤ max_end → it is covered.

[[1,4],[3,6],[2,8]] → sort → [1,4],[2,8],[3,6]
max_end=0:  [1,4] end=4>0  → not covered, max_end=4
            [2,8] end=8>4  → not covered, max_end=8
            [3,6] end=6<=8 → covered
Result: 2 not covered  ✓
```

---

## Flavour C: Cover a Range with Minimum Intervals

Given intervals and a target range, find minimum intervals needed to fully
cover it. Classic "Jump Game on intervals":

```
Sort by start. From current position, pick whichever interval
extends furthest to the right. Jump to its end. Repeat.

intervals = [[1,2],[1,5],[3,7],[6,10]], cover [1,10]
  pos=1: candidates [1,2],[1,5] → max_end=5 → jump, count=1
  pos=5: candidates [3,7] → max_end=7 → jump, count=2
  pos=7: candidates [6,10] → max_end=10 → jump, count=3
  But optimal: [1,5]+[3,7] covers [1,7]; [6,10] covers rest = 3 intervals?
  Wait, [1,5] then [3,10]? → only 2 steps if [6,10] reachable from 5:
  pos=1 → max_end from [1,5],[1,2]=5; jump=1, pos=5
  pos=5 → max_end from [3,7]=7, but [6,10] needs start≤5 → only [3,7]
  pos=7 → [6,10] start=6≤7 → max_end=10; jump=2, done  → 3 jumps?
  Hmm, re-check: [[1,5],[3,7],[6,10]] → 3 intervals.
  But [[1,5],[3,10]] covers [1,10] in 2 if [3,10] existed.
  With given input: minimum is 3 jumps. ✓
```

---

## Templates

```python
# Flavour A: LC 435
def erase_overlap(intervals):
    intervals.sort(key=lambda x: x[1])
    keep, last_end = 1, intervals[0][1]
    for s, e in intervals[1:]:
        if s >= last_end:
            keep += 1; last_end = e
    return len(intervals) - keep

# Flavour B: LC 1288
def remove_covered(intervals):
    intervals.sort(key=lambda x: (x[0], -x[1]))
    count, max_end = 0, 0
    for s, e in intervals:
        if e > max_end:
            count += 1; max_end = e
    return count

# Flavour C: Cover range [start, end]
def min_to_cover(intervals, start, end):
    intervals.sort(key=lambda x: x[0])
    count, current, i = 0, start, 0
    while current < end:
        furthest = current
        while i < len(intervals) and intervals[i][0] <= current:
            furthest = max(furthest, intervals[i][1]); i += 1
        if furthest == current: return -1   # impossible
        count += 1; current = furthest
    return count
```

---

## Related LeetCode Problems

| #    | Problem                        | Difficulty | Flavour |
| ---- | ------------------------------ | ---------- | ------- |
| 435  | Non-Overlapping Intervals      | Medium     | A       |
| 1288 | Remove Covered Intervals       | Medium     | B       |
| 1024 | Video Stitching                | Medium     | C       |
| 1326 | Minimum Taps to Water a Garden | Hard       | C       |

---

## Files in This Sub-folder

| File                     | Content                                            |
| ------------------------ | -------------------------------------------------- |
| `01_minimum_removals.py` | LC 435, LC 452, LC 1288, cover-range, LC 1326 taps |
