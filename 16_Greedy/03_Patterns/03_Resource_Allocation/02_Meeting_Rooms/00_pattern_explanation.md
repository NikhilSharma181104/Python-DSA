# Sub-Pattern: Meeting Rooms II — Minimum Conference Rooms

## Problem

Given meeting time intervals `[start, end]`, find the minimum number of
conference rooms required.

---

## Connection to Minimum Platforms

Identical problem, slightly different boundary condition:

|          | Trains (Platforms)                                             | Meetings (Rooms)                                                          |
| -------- | -------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Boundary | `arr <= dep` (≤)                                               | `start < end` (<)                                                         |
| Why?     | Arriving train uses platform even if another departs same time | Meeting ending at T frees the room; next meeting starting at T can use it |

---

## Approach 1: Two-Pointer (Sort starts and ends separately)

```
intervals = [[0,30],[5,10],[15,20]]
starts = [0, 5, 15]   ends = [10, 20, 30]

i=0 j=0: starts[0]=0  < ends[0]=10  → rooms=1 (max=1) i=1
i=1 j=0: starts[1]=5  < ends[0]=10  → rooms=2 (max=2) i=2
i=2 j=0: starts[2]=15 >= ends[0]=10 → rooms=1         j=1
         (room freed when end=10, new meeting starts at 15)
i=2 j=1: starts[2]=15 < ends[1]=20  → rooms=2 (max=2) i=3
Loop ends → result = 2
```

**Note:** uses `<` not `<=` — a meeting ending at 10 frees the room
before a meeting starting at 10 begins.

---

## Approach 2: Min-Heap (more intuitive)

Heap stores end times of ongoing meetings.

- New meeting starts: if `heap[0] <= start` → a room is free → reuse it.
- Else → open a new room.

```python
intervals.sort(key=lambda x: x[0])   # sort by start
heap = []   # min-heap of end times
for start, end in intervals:
    if heap and heap[0] <= start:     # room freed (strict <=)
        heapq.heapreplace(heap, end)
    else:
        heapq.heappush(heap, end)     # new room
return len(heap)
```

---

## Template

```python
# Two-pointer
def min_meeting_rooms(intervals):
    starts = sorted(i[0] for i in intervals)
    ends   = sorted(i[1] for i in intervals)
    rooms = 0; max_rooms = 0; j = 0
    for start in starts:
        if start < ends[j]:   # ← < not <=
            rooms += 1
            max_rooms = max(max_rooms, rooms)
        else:
            j += 1   # a room freed
    return max_rooms
```

---

## Time & Space

| Approach    | Time       | Space                |
| ----------- | ---------- | -------------------- |
| Two-pointer | O(n log n) | O(n) for sort arrays |
| Min-heap    | O(n log n) | O(n) heap            |

---

## Related LeetCode Problems

| #    | Problem                                    | Difficulty |
| ---- | ------------------------------------------ | ---------- |
| 252  | Meeting Rooms (can one person attend all?) | Easy       |
| 253  | Meeting Rooms II (min rooms)               | Medium     |
| 2402 | Meeting Rooms III (which room)             | Hard       |

---

## Files in This Sub-folder

| File                  | Content                                                 |
| --------------------- | ------------------------------------------------------- |
| `01_meeting_rooms.py` | LC 252, LC 253 two-pointer + heap, LC 2402 hard variant |
