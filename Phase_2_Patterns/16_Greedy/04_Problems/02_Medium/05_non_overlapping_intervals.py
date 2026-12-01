# ============================================================
# Non-Overlapping Intervals  (LeetCode 435 - Medium)
# ============================================================
# See 03_Patterns/01_Interval_Greedy for full explanation.
#
# Find minimum number of intervals to remove so none overlap.
# = total - max_non_overlapping (Activity Selection).
#
# Greedy: sort by end time. Keep intervals that start >= last_end.
# Count kept; answer = total - kept.
#
# intervals = [[1,2],[2,3],[3,4],[1,3]]
# Sort by end: [1,2],[1,3],[2,3],[3,4]
# Keep [1,2] last_end=2
# Skip [1,3] start=1 < 2
# Keep [2,3] last_end=3
# Keep [3,4] last_end=4
# kept=3 → remove=4-3=1
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """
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


if __name__ == "__main__":
    cases = [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
        ([[1,100],[11,22],[1,11],[2,12]], 2),
    ]
    for ivs, exp in cases:
        r = erase_overlap_intervals([x[:] for x in ivs])
        print(f"  {ivs} → remove {r}  {'✓' if r==exp else '✗'}")
