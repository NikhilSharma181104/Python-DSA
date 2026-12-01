# ============================================================
# Minimum Platforms Required
# ============================================================
# Given arrival and departure times of trains, find the minimum
# number of platforms required so no train has to wait.
#
# Key insight: min platforms = peak simultaneous trains present.
# A train at [arr, dep] occupies a platform the entire time.
# If arr[i] <= dep[j]: a new train arrived before the earliest
# departure → need one more platform.
#
# Trace:
#   arr = [900, 940, 950, 1100, 1500, 1800]
#   dep = [910, 1200, 1120, 1130, 1900, 2000]
#   Sorted:
#   arr: [900, 940, 950, 1100, 1500, 1800]
#   dep: [910, 1120, 1130, 1200, 1900, 2000]
#
#   i=0 j=0: 900<=910 → +1 (max=1) i=1
#   i=1 j=0: 940> 910 → -1        j=1
#   i=1 j=1: 940<=1120→ +1 (max=1) i=2
#   i=2 j=1: 950<=1120→ +1 (max=2) i=3
#   i=3 j=1:1100<=1120→ +1 (max=3) i=4
#   i=4 j=1:1500>1120 → -1        j=2
#   ... → result = 3
#
# Time: O(n log n)  Space: O(1) two-pointer / O(n) heap
# ============================================================

import heapq
from typing import List, Tuple


# ----------------------------------------------------------
# Approach 1: Two-Pointer on sorted arrays  O(n log n) / O(1)
# ----------------------------------------------------------
def min_platforms(arr: List[int], dep: List[int]) -> int:
    """
    Return minimum platforms needed.
    arr: arrival times, dep: departure times (same length, 1-indexed times)

    >>> min_platforms([900,940,950,1100,1500,1800], [910,1200,1120,1130,1900,2000])
    3
    >>> min_platforms([900,1100],[1100,1200])
    1
    >>> min_platforms([900],[1000])
    1
    """
    n = len(arr)
    arr = sorted(arr)
    dep = sorted(dep)

    count     = 0
    max_count = 0
    i = j = 0

    while i < n:
        if arr[i] <= dep[j]:    # train arrives before/at earliest departure
            count    += 1
            max_count = max(max_count, count)
            i        += 1
        else:                   # a train departs → free a platform
            count -= 1
            j     += 1

    return max_count


# ----------------------------------------------------------
# Approach 2: Min-Heap  O(n log n) / O(n)
# More intuitive: heap of "when does each platform become free"
# ----------------------------------------------------------
def min_platforms_heap(intervals: List[Tuple[int, int]]) -> int:
    """
    intervals: list of (arrival, departure) pairs.
    Min-heap tracks the earliest time any platform becomes free.
    If current arrival >= min heap top → reuse that platform.
    Otherwise → allocate a new platform.

    >>> min_platforms_heap([(900,910),(940,1200),(950,1120),(1100,1130),(1500,1900),(1800,2000)])
    3
    """
    if not intervals:
        return 0

    intervals = sorted(intervals, key=lambda x: x[0])  # sort by arrival
    heap: List[int] = []   # min-heap of departure times

    for arr, dep in intervals:
        if heap and heap[0] <= arr:          # platform freed at/before arrival
            heapq.heapreplace(heap, dep)     # reuse — update departure
        else:
            heapq.heappush(heap, dep)        # need new platform

    return len(heap)


# ----------------------------------------------------------
# Variant: also return which trains share each platform
# ----------------------------------------------------------
def assign_platforms(arr: List[int],
                     dep: List[int]) -> Tuple[int, List[List[int]]]:
    """
    Returns (num_platforms, platform_assignments) where
    platform_assignments[p] = list of train indices on platform p.
    """
    n         = len(arr)
    trains    = sorted(range(n), key=lambda i: arr[i])
    heap: List[Tuple[int, int]] = []   # (departure_time, platform_id)
    assignments: List[List[int]] = []
    plat_of: List[int] = [0] * n

    for train_idx in trains:
        a, d = arr[train_idx], dep[train_idx]
        if heap and heap[0][0] <= a:
            _, plat_id = heapq.heappop(heap)
        else:
            plat_id = len(assignments)
            assignments.append([])
        assignments[plat_id].append(train_idx)
        plat_of[train_idx] = plat_id
        heapq.heappush(heap, (d, plat_id))

    return len(assignments), assignments


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Minimum Platforms — Two-Pointer ===")
    cases = [
        ([900, 940, 950, 1100, 1500, 1800],
         [910, 1200, 1120, 1130, 1900, 2000], 3),
        ([900, 1100], [1100, 1200], 1),
        ([100, 200, 300], [900, 800, 700], 3),
        ([900], [1000], 1),
    ]
    for arr, dep, exp in cases:
        r = min_platforms(arr[:], dep[:])
        print(f"  arr={arr}")
        print(f"  dep={dep}")
        print(f"  result={r}  {'✓' if r==exp else '✗'}\n")

    print("=== Minimum Platforms — Heap ===")
    intervals = [(900,910),(940,1200),(950,1120),(1100,1130),(1500,1900),(1800,2000)]
    r = min_platforms_heap(intervals)
    print(f"  intervals={intervals}")
    print(f"  result={r}  {'✓' if r==3 else '✗'}\n")

    print("=== Platform Assignment ===")
    arr = [900, 940, 950, 1100, 1500, 1800]
    dep = [910, 1200, 1120, 1130, 1900, 2000]
    num, assign = assign_platforms(arr, dep)
    print(f"  Platforms needed: {num}")
    for p, trains in enumerate(assign):
        print(f"  Platform {p+1}: trains {trains} "
              f"→ {[(arr[t], dep[t]) for t in trains]}")
