# Sub-Pattern: Minimum Platforms Required

## Problem

Given arrival and departure times of all trains at a station, find the
minimum number of platforms required so no train has to wait.

---

## Key Insight

A platform is needed for every train that has **arrived but not yet departed**.
The minimum platforms = peak number of trains present simultaneously.

```
arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]

Sort both arrays separately:
arr: [900, 940, 950, 1100, 1500, 1800]
dep: [910, 1120, 1130, 1200, 1900, 2000]

Two-pointer sweep:
  i=0 j=0: arr[0]=900 <= dep[0]=910  → count=1 (max=1) i=1
  i=1 j=0: arr[1]=940 >  dep[0]=910  → count=0         j=1
  i=1 j=1: arr[1]=940 <= dep[1]=1120 → count=1 (max=1) i=2
  i=2 j=1: arr[2]=950 <= dep[1]=1120 → count=2 (max=2) i=3
  i=3 j=1: arr[3]=1100 <=dep[1]=1120 → count=3 (max=3) i=4
  i=4 j=1: arr[4]=1500 > dep[1]=1120 → count=2         j=2
  i=4 j=2: arr[4]=1500 > dep[2]=1130 → count=1         j=3
  i=4 j=3: arr[4]=1500 > dep[3]=1200 → count=0         j=4
  i=4 j=4: arr[4]=1500 <= dep[4]=1900→ count=1         i=5
  i=5 j=4: arr[5]=1800 <= dep[4]=1900→ count=2         i=6
  Loop ends (i >= n=6)
  Result: max = 3
```

---

## Why `arr[i] <= dep[j]`?

A train arriving at time T occupies a platform even if another train
departs at T (the departing train's platform isn't free until it leaves).
Using `<=` ensures we count both events correctly at the same timestamp.

---

## Template

```python
def min_platforms(arr, dep):
    arr.sort(); dep.sort()
    n = len(arr)
    count = 0; max_count = 0
    i = 0; j = 0
    while i < n:
        if arr[i] <= dep[j]:
            count += 1
            max_count = max(max_count, count)
            i += 1
        else:
            count -= 1
            j += 1
    return max_count
```

---

## Time & Space

|       | Complexity                        |
| ----- | --------------------------------- |
| Time  | O(n log n) — dominated by sorting |
| Space | O(1) — two-pointer in-place       |

---

## Files in This Sub-folder

| File                      | Content                                   |
| ------------------------- | ----------------------------------------- |
| `01_minimum_platforms.py` | Two-pointer + heap approaches, edge cases |
