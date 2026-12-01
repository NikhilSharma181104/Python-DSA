# Pattern 3: Resource Allocation

## What is it?

Problems where multiple events compete for a **limited number of shared
resources** (platforms, rooms, servers) and we need to find the minimum
number of resources required to handle all events without conflict.

The unifying insight:
> The minimum resources needed at any moment = the maximum number of
> **simultaneously active** events at any point in time.

---

## Core Idea: Simultaneous Events = Resource Demand

```
Events (trains): arrivals=[900,940,950,1100], departures=[910,1200,1120,1130]

Timeline (sorted events):
  900  arrive  → platforms=1  (max=1)
  910  depart  → platforms=0
  940  arrive  → platforms=1
  950  arrive  → platforms=2  (max=2)
 1100  arrive  → platforms=3  (max=3)
 1120  depart  → platforms=2
 ...

Minimum platforms needed = 3
```

---

## Two Equivalent Approaches

### Approach A: Two-Pointer on Sorted Arrays
Sort arrivals and departures separately. Use two pointers — increment
count when next event is an arrival, decrement when it's a departure.

```python
arr.sort(); dep.sort()
i, j = 0, 0; count = 0; max_count = 0
while i < n:
    if arr[i] <= dep[j]:     # arrival before next departure
        count += 1; i += 1
    else:
        count -= 1; j += 1
    max_count = max(max_count, count)
return max_count
```

### Approach B: Min-Heap
Process events sorted by start time. Use a min-heap of end times.
If the earliest-ending event finishes before current start → reuse the resource.
Otherwise → allocate a new resource.

```python
events.sort(key=lambda x: x[0])
heap = []  # min-heap of end times
for start, end in events:
    if heap and heap[0] <= start:
        heapq.heapreplace(heap, end)   # reuse resource
    else:
        heapq.heappush(heap, end)      # new resource
return len(heap)
```

---

## Two Sub-Problems

### Minimum Platforms (Trains)
```
arrival <= departure (same time: arriving train uses an occupied platform
                                  before departing train frees it)
→ use <=  in two-pointer comparison
```

### Minimum Meeting Rooms (Meetings)
```
start < end (same time: a meeting ending at t and one starting at t
             can share the same room — the room is free first)
→ use <  in heap comparison
```

**Key difference:** platforms use `<=` (train must wait); rooms use `<`
(room can be reused at the exact end time).

---

## Time & Space

| Approach      | Time       | Space |
| ------------- | ---------- | ----- |
| Two-pointer   | O(n log n) | O(1)  |
| Min-heap      | O(n log n) | O(n)  |

Both give the same answer; two-pointer is more space-efficient.

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 253 | Meeting Rooms II | Medium |
| — | Minimum Platforms (GFG) | Medium |
| 2402 | Meeting Rooms III | Hard |

---

## Files in This Section

| Folder | Content |
|--------|---------|
| `01_Minimum_Platforms_Rooms/` | Minimum platforms — two-pointer approach |
| `02_Meeting_Rooms/`           | Meeting Rooms II — heap + two-pointer    |
