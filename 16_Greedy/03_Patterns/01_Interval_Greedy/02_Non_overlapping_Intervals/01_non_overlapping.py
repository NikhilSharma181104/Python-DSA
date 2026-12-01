# ============================================================
# Non-Overlapping Intervals
# ============================================================
# Given a collection of intervals, find the minimum number of
# intervals you need to remove to make the rest non-overlapping.
#
# Key insight: this is the COMPLEMENT of Activity Selection.
#   min_removals = total - max_non_overlapping_count
#
# Greedy: sort by END time. Keep a running "last_end".
# If an interval starts before last_end → it overlaps → remove it.
# Otherwise keep it and update last_end.
#
# Trace — [[1,2],[2,3],[3,4],[1,3]]:
#   Sort by end: [1,2],[1,3],[2,3],[3,4]
#   Keep [1,2]  last_end=2
#   Skip [1,3]  start=1 < 2 → overlap (+1 removal)
#   Keep [2,3]  start=2 >= 2, last_end=3
#   Keep [3,4]  start=3 >= 3, last_end=4
#   Removals = 4 - 3 = 1  ✓
#
# Time: O(n log n)  |  Space: O(1)
# ============================================================

from typing import List


# ----------------------------------------------------------
# LeetCode 435: Minimum Removals  (Medium)
# ----------------------------------------------------------
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """
    Return the minimum number of intervals to remove so that
    the remaining intervals do not overlap.

    >>> erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])
    1
    >>> erase_overlap_intervals([[1,2],[1,2],[1,2]])
    2
    >>> erase_overlap_intervals([[1,2],[2,3]])
    0
    """
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[1])   # sort by end time
    keep     = 1
    last_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start >= last_end:   # non-overlapping: keep
            keep    += 1
            last_end = end
        # else overlapping: skip (implicitly counted as removed)

    return len(intervals) - keep


# ----------------------------------------------------------
# Variant: actually return which intervals to remove
# ----------------------------------------------------------
def find_intervals_to_remove(intervals: List[List[int]]) -> List[List[int]]:
    """
    Return the actual intervals that should be removed.
    """
    if not intervals:
        return []

    indexed = sorted(enumerate(intervals), key=lambda x: x[1][1])
    removed  = []
    last_end = indexed[0][1][1]

    for orig_idx, (start, end) in indexed[1:]:
        if start >= last_end:
            last_end = end
        else:
            removed.append(intervals[orig_idx])   # this interval is removed

    return removed


# ----------------------------------------------------------
# LeetCode 452: Minimum Arrows to Burst Balloons  (Medium)
# ----------------------------------------------------------
# Balloons: [x_start, x_end].
# Arrow at position x bursts all balloons where x_start <= x <= x_end.
# Find minimum arrows.
#
# Observation: overlapping balloons share one arrow.
# "Minimum arrows" = maximum groups of non-overlapping balloons.
# Sort by end. Fire at end of first balloon.
# Any balloon whose start > previous arrow_pos needs a new arrow.
#
# Trace — [[10,16],[2,8],[1,6],[7,12]]:
#   Sort by end: [1,6],[2,8],[7,12],[10,16]
#   Arrow at 6  → [1,6] burst, [2,8] also burst (2<=6<=8)
#   [7,12]: start=7 > 6 → new arrow at 12
#   [10,16]: start=10 <= 12 → burst
#   Total arrows: 2  ✓
# ----------------------------------------------------------
def find_min_arrow_shots(points: List[List[int]]) -> int:
    """
    >>> find_min_arrow_shots([[10,16],[2,8],[1,6],[7,12]])
    2
    >>> find_min_arrow_shots([[1,2],[3,4],[5,6],[7,8]])
    4
    >>> find_min_arrow_shots([[1,2],[2,3],[3,4],[4,5]])
    2
    """
    if not points:
        return 0

    points.sort(key=lambda x: x[1])
    arrows    = 1
    arrow_pos = points[0][1]

    for start, end in points[1:]:
        if start > arrow_pos:       # new cluster needed
            arrows   += 1
            arrow_pos = end

    return arrows


# ----------------------------------------------------------
# LeetCode 56: Merge Intervals  (Medium)
# ----------------------------------------------------------
# Merge all overlapping intervals and return the result.
# Sort by start. If current overlaps last merged → extend it.
# ----------------------------------------------------------
def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    >>> merge_intervals([[1,3],[2,6],[8,10],[15,18]])
    [[1, 6], [8, 10], [15, 18]]
    >>> merge_intervals([[1,4],[4,5]])
    [[1, 5]]
    """
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0][:]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:              # overlapping or touching
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    return merged


# ----------------------------------------------------------
# LeetCode 57: Insert Interval  (Medium)
# ----------------------------------------------------------
def insert_interval(intervals: List[List[int]],
                    new_interval: List[int]) -> List[List[int]]:
    """
    Insert new_interval into sorted non-overlapping intervals and merge.
    Three phases:
      1. Copy all intervals that end before new_interval starts.
      2. Merge all that overlap with new_interval.
      3. Copy the rest.

    >>> insert_interval([[1,3],[6,9]], [2,5])
    [[1, 5], [6, 9]]
    >>> insert_interval([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8])
    [[1, 2], [3, 10], [12, 16]]
    """
    result = []
    i, n   = 0, len(intervals)

    # Phase 1: intervals entirely before new_interval
    while i < n and intervals[i][1] < new_interval[0]:
        result.append(intervals[i])
        i += 1

    # Phase 2: merge overlapping intervals
    while i < n and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1
    result.append(new_interval)

    # Phase 3: intervals entirely after new_interval
    while i < n:
        result.append(intervals[i])
        i += 1

    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 435 — Erase Overlap Intervals")
    print("=" * 55)
    cases = [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
    ]
    for ivs, exp in cases:
        r = erase_overlap_intervals([x[:] for x in ivs])
        print(f"  {ivs}: remove {r}  {'✓' if r==exp else '✗'}")
        removed = find_intervals_to_remove([x[:] for x in ivs])
        print(f"    Removed intervals: {removed}")

    print("\n" + "=" * 55)
    print("LC 452 — Minimum Arrow Shots")
    print("=" * 55)
    arrow_cases = [
        ([[10,16],[2,8],[1,6],[7,12]], 2),
        ([[1,2],[3,4],[5,6],[7,8]],    4),
        ([[1,2],[2,3],[3,4],[4,5]],    2),
    ]
    for pts, exp in arrow_cases:
        r = find_min_arrow_shots([p[:] for p in pts])
        print(f"  {pts}: {r} arrows  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 56 — Merge Intervals")
    print("=" * 55)
    merge_cases = [
        ([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]]),
        ([[1,4],[4,5]],               [[1,5]]),
    ]
    for ivs, exp in merge_cases:
        r = merge_intervals([x[:] for x in ivs])
        print(f"  {ivs} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 57 — Insert Interval")
    print("=" * 55)
    insert_cases = [
        ([[1,3],[6,9]],                      [2,5],  [[1,5],[6,9]]),
        ([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8],  [[1,2],[3,10],[12,16]]),
        ([],                                [5,7],  [[5,7]]),
        ([[1,5]],                           [2,3],  [[1,5]]),
    ]
    for ivs, new, exp in insert_cases:
        r = insert_interval([x[:] for x in ivs], new[:])
        print(f"  insert {new} into {ivs}\n    → {r}  {'✓' if r==exp else '✗'}")
