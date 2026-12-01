# ============================================================
# Minimum Removals — Interval Problems
# ============================================================
# This file focuses on problems where we COUNT or FIND intervals
# to remove / adjust so a condition is satisfied.
#
# Topics covered:
#   1. Minimum interval removals to eliminate all overlaps (LC 435)
#   2. Minimum arrows to burst all balloons (LC 452)
#   3. Remove covered intervals (LC 1288)
#   4. Minimum number of intervals to cover a range
#
# Core greedy principle: sort by end time, greedily keep as many
# intervals as possible → minimum removals = total - kept.
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. LC 435: Erase Overlap Intervals  (Medium)
# ----------------------------------------------------------
# Sort by end time; keep intervals that start after (or at)
# the end of the last kept interval.
# ----------------------------------------------------------
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """
    Minimum removals to make intervals non-overlapping.

    >>> erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])
    1
    >>> erase_overlap_intervals([[1,2],[1,2],[1,2]])
    2
    >>> erase_overlap_intervals([[1,2],[2,3]])
    0
    """
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    keep, last_end = 1, intervals[0][1]
    for s, e in intervals[1:]:
        if s >= last_end:
            keep    += 1
            last_end = e
    return len(intervals) - keep


# ----------------------------------------------------------
# 2. LC 452: Minimum Arrows to Burst Balloons  (Medium)
# ----------------------------------------------------------
# Sort by right edge; shoot arrow at right edge of first balloon.
# Every subsequent balloon whose left edge > arrow_pos needs a new arrow.
# ----------------------------------------------------------
def find_min_arrow_shots(points: List[List[int]]) -> int:
    """
    >>> find_min_arrow_shots([[10,16],[2,8],[1,6],[7,12]])
    2
    >>> find_min_arrow_shots([[1,2],[3,4],[5,6],[7,8]])
    4
    """
    if not points:
        return 0
    points.sort(key=lambda x: x[1])
    arrows, pos = 1, points[0][1]
    for s, e in points[1:]:
        if s > pos:
            arrows += 1
            pos     = e
    return arrows


# ----------------------------------------------------------
# 3. LC 1288: Remove Covered Intervals  (Medium)
# ----------------------------------------------------------
# An interval [a,b] is covered by [c,d] if c<=a and b<=d.
# Return the number of intervals NOT covered by any other.
#
# Approach:
#   Sort by start ASC, then by end DESC (longer interval first).
#   Track max_end seen so far; if current end <= max_end it is covered.
#
# Trace — [[1,4],[3,6],[2,8]]:
#   Sort: [1,4],[2,8],[3,6]  (start ASC, end DESC on tie)
#   max_end=0
#   [1,4]: end=4 > 0 → not covered, max_end=4
#   [2,8]: end=8 > 4 → not covered, max_end=8
#   [3,6]: end=6 <= 8 → covered
#   Result: 2  ✓
# ----------------------------------------------------------
def remove_covered_intervals(intervals: List[List[int]]) -> int:
    """
    Return count of intervals NOT covered by any other interval.

    >>> remove_covered_intervals([[1,4],[3,6],[2,8]])
    2
    >>> remove_covered_intervals([[1,2],[1,4],[3,4]])
    1
    """
    intervals.sort(key=lambda x: (x[0], -x[1]))   # start ASC, end DESC
    count, max_end = 0, 0
    for s, e in intervals:
        if e > max_end:
            count  += 1
            max_end = e
    return count


# ----------------------------------------------------------
# 4. Minimum Intervals to Cover a Range [target_start, target_end]
# ----------------------------------------------------------
# Given intervals and a target range, find the minimum number of
# intervals needed to fully cover it (intervals may overlap; we
# always jump as far right as possible from current position).
#
# This is the classic "Jump Game on intervals" variant.
#
# Approach:
#   Sort by start. Use a greedy sweep:
#   At each step, from current position, pick the interval that
#   extends the furthest rightward.
#
# Time: O(n log n)
# ----------------------------------------------------------
def min_intervals_to_cover(intervals: List[List[int]],
                            start: int, end: int) -> int:
    """
    Return min number of intervals to cover [start, end].
    Return -1 if impossible.

    >>> min_intervals_to_cover([[1,2],[1,5],[3,7],[6,10]], 1, 10)
    2
    >>> min_intervals_to_cover([[1,2],[3,4]], 1, 5)
    -1
    """
    intervals.sort(key=lambda x: x[0])
    count    = 0
    current  = start   # need to reach at least this far
    i        = 0
    n        = len(intervals)

    while current < end:
        furthest = current
        # Among all intervals starting <= current, find max end
        while i < n and intervals[i][0] <= current:
            furthest = max(furthest, intervals[i][1])
            i += 1
        if furthest == current:   # no progress → impossible
            return -1
        count  += 1
        current = furthest        # jump to furthest reachable

    return count


# ----------------------------------------------------------
# 5. Minimum Taps to Water Garden  (LC 1326 — Hard)
# ----------------------------------------------------------
# Garden [0, n]; taps at positions 0..n, each covers [i-r[i], i+r[i]].
# Minimum taps to open to water the full garden.
# Reduces to "minimum intervals to cover [0, n]".
# ----------------------------------------------------------
def min_taps(n: int, ranges: List[int]) -> int:
    """
    >>> min_taps(5, [3,4,1,1,0,0])
    1
    >>> min_taps(3, [0,0,0,0])
    -1
    """
    # Convert taps → intervals
    intervals = []
    for i, r in enumerate(ranges):
        if r > 0:
            intervals.append([max(0, i - r), min(n, i + r)])

    intervals.sort(key=lambda x: x[0])
    count    = 0
    current  = 0
    i        = 0
    ln       = len(intervals)

    while current < n:
        furthest = current
        while i < ln and intervals[i][0] <= current:
            furthest = max(furthest, intervals[i][1])
            i += 1
        if furthest == current:
            return -1
        count  += 1
        current = furthest

    return count


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("1. LC 435 — Erase Overlap Intervals")
    print("=" * 55)
    for ivs, exp in [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
    ]:
        r = erase_overlap_intervals([x[:] for x in ivs])
        print(f"  {ivs} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("2. LC 452 — Minimum Arrow Shots")
    print("=" * 55)
    for pts, exp in [
        ([[10,16],[2,8],[1,6],[7,12]], 2),
        ([[1,2],[3,4],[5,6],[7,8]],    4),
    ]:
        r = find_min_arrow_shots([p[:] for p in pts])
        print(f"  {pts} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("3. LC 1288 — Remove Covered Intervals")
    print("=" * 55)
    for ivs, exp in [
        ([[1,4],[3,6],[2,8]], 2),
        ([[1,2],[1,4],[3,4]], 1),
    ]:
        r = remove_covered_intervals([x[:] for x in ivs])
        print(f"  {ivs} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("4. Min Intervals to Cover a Range")
    print("=" * 55)
    for ivs, s, e, exp in [
        ([[1,2],[1,5],[3,7],[6,10]], 1, 10, 2),
        ([[1,2],[3,4]],             1, 5,  -1),
    ]:
        r = min_intervals_to_cover([x[:] for x in ivs], s, e)
        print(f"  cover [{s},{e}] with {ivs}: {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("5. LC 1326 — Minimum Taps")
    print("=" * 55)
    for n, rng, exp in [
        (5, [3,4,1,1,0,0], 1),
        (3, [0,0,0,0],    -1),
        (7, [1,2,1,0,2,1,0,1], 3),
    ]:
        r = min_taps(n, rng)
        print(f"  n={n}, ranges={rng}: {r}  {'✓' if r==exp else '✗'}")
