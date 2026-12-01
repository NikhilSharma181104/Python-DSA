# ============================================================
# Activity Selection — Maximum Non-Overlapping Intervals
# ============================================================
# Select the maximum number of non-overlapping activities.
# Greedy: always pick the activity that ends earliest.
#
# activities = [(1,4),(3,5),(0,6),(5,7),(3,9),(5,9),(6,10),(8,11),(8,12),(2,14),(12,16)]
# Sorted by end: (1,4),(3,5),(0,6),(5,7),(3,9),(5,9),(6,10),(8,11),(8,12),(2,14),(12,16)
#
# Pick (1,4):  last_end=4
# Skip (3,5):  3 < 4
# Skip (0,6):  0 < 4
# Pick (5,7):  5 >= 4  last_end=7
# Skip (3,9):  3 < 7
# Skip (5,9):  5 < 7
# Skip (6,10): 6 < 7
# Pick (8,11): 8 >= 7  last_end=11
# Skip (8,12): 8 < 11
# Skip (2,14): 2 < 11
# Pick (12,16):12 >= 11 last_end=16
# Selected: 4 activities
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List, Tuple


def max_activities(intervals: List[List[int]]) -> List[List[int]]:
    """Return the maximum set of non-overlapping intervals."""
    intervals.sort(key=lambda x: x[1])   # sort by end time
    selected = []
    last_end = float("-inf")

    for start, end in intervals:
        if start >= last_end:
            selected.append([start, end])
            last_end = end

    return selected


def count_max_activities(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda x: x[1])
    count, last_end = 0, float("-inf")
    for start, end in intervals:
        if start >= last_end:
            count   += 1
            last_end = end
    return count


# ----------------------------------------------------------
# LeetCode 435: Non-Overlapping Intervals  (Medium)
# ----------------------------------------------------------
# Find minimum number of intervals to REMOVE so none overlap.
# = total - max_non_overlapping
# ----------------------------------------------------------
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    keep     = 1
    last_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start >= last_end:
            keep    += 1
            last_end = end

    return len(intervals) - keep


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Activity Selection ===")
    acts = [[1,4],[3,5],[0,6],[5,7],[3,9],[5,9],[6,10],[8,11],[8,12],[2,14],[12,16]]
    sel  = max_activities([a[:] for a in acts])
    print(f"  Selected {len(sel)}: {sel}")   # 4

    print("\n=== Non-Overlapping (LC 435) ===")
    cases = [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
    ]
    for intervals, exp in cases:
        r = erase_overlap_intervals(intervals)
        print(f"  {intervals}: remove {r}  {'✓' if r==exp else '✗'}")
