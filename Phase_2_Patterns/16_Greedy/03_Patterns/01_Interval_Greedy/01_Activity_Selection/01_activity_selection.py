# ============================================================
# Activity Selection — Maximum Non-Overlapping Intervals
# ============================================================
# Pattern: Sort by finish time. Always pick the next activity
#          that starts after (or at) the last selected finish.
#
# Why "finish time"?
#   Picking the earliest-ending activity leaves maximum room
#   for future activities — classic exchange argument proof.
#
# Trace:
#   activities = [(1,4),(3,5),(0,6),(5,7),(3,9),(5,9),(6,10),(8,11),(8,12),(2,14),(12,16)]
#   Sorted by end:
#     (1,4)  ← pick, last_end=4
#     (3,5)  ← skip  (3 < 4)
#     (0,6)  ← skip  (0 < 4)
#     (5,7)  ← pick  (5 >= 4), last_end=7
#     (3,9)  ← skip
#     (5,9)  ← skip
#     (6,10) ← skip
#     (8,11) ← pick  (8 >= 7), last_end=11
#     (8,12) ← skip
#     (2,14) ← skip
#     (12,16)← pick  (12 >= 11), last_end=16
#   Selected: 4 activities
#
# Time: O(n log n)  |  Space: O(1)
# ============================================================

from typing import List


# ----------------------------------------------------------
# Core: return selected activities
# ----------------------------------------------------------
def activity_selection(intervals: List[List[int]]) -> List[List[int]]:
    """
    Select the maximum set of non-overlapping intervals.
    intervals: list of [start, end]
    """
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[1])   # sort by end time
    selected = [intervals[0]]

    for start, end in intervals[1:]:
        if start >= selected[-1][1]:      # starts after last selected ends
            selected.append([start, end])

    return selected


def count_max_activities(intervals: List[List[int]]) -> int:
    """Return only the count (no list allocation)."""
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    count, last_end = 1, intervals[0][1]
    for start, end in intervals[1:]:
        if start >= last_end:
            count   += 1
            last_end = end
    return count


# ----------------------------------------------------------
# LeetCode 435: Non-Overlapping Intervals  (Medium)
# ----------------------------------------------------------
# Find the MINIMUM number of intervals to remove so that the
# remaining intervals are non-overlapping.
# = total - max_non_overlapping
# ----------------------------------------------------------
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
    for start, end in intervals[1:]:
        if start >= last_end:
            keep    += 1
            last_end = end
    return len(intervals) - keep


# ----------------------------------------------------------
# LeetCode 646: Maximum Length of Pair Chain  (Medium)
# ----------------------------------------------------------
# Pairs [a,b]: chain rule c > b (strict).
# Identical to activity selection with strict inequality.
# ----------------------------------------------------------
def find_longest_chain(pairs: List[List[int]]) -> int:
    """
    >>> find_longest_chain([[1,2],[2,3],[3,4]])
    2
    >>> find_longest_chain([[1,2],[7,8],[4,5]])
    3
    """
    pairs.sort(key=lambda x: x[1])
    count, last_end = 0, float('-inf')
    for a, b in pairs:
        if a > last_end:          # strict inequality for chain
            count   += 1
            last_end = b
    return count


# ----------------------------------------------------------
# Variant: Activity Selection with indices (print which jobs)
# ----------------------------------------------------------
def activity_selection_with_indices(start: List[int],
                                    finish: List[int]) -> List[int]:
    """
    Classic version — returns 0-based indices of selected activities.
    start[i] and finish[i] describe activity i.
    """
    n          = len(start)
    order      = sorted(range(n), key=lambda i: finish[i])
    selected   = [order[0]]
    last_end   = finish[order[0]]

    for i in order[1:]:
        if start[i] >= last_end:
            selected.append(i)
            last_end = finish[i]

    return selected


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("Activity Selection")
    print("=" * 55)

    acts = [[1,4],[3,5],[0,6],[5,7],[3,9],[5,9],[6,10],[8,11],[8,12],[2,14],[12,16]]
    sel  = activity_selection([a[:] for a in acts])
    print(f"Selected ({len(sel)}): {sel}")          # 4

    start  = [1, 3, 0, 5, 8, 5]
    finish = [2, 4, 6, 7, 9, 9]
    idx    = activity_selection_with_indices(start, finish)
    print(f"Indices: {idx}  → activities: {[(start[i],finish[i]) for i in idx]}")

    print("\n" + "=" * 55)
    print("LC 435 — Non-Overlapping Intervals")
    print("=" * 55)
    cases_435 = [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
    ]
    for ivs, exp in cases_435:
        r = erase_overlap_intervals([x[:] for x in ivs])
        print(f"  {ivs} → remove {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 646 — Maximum Length of Pair Chain")
    print("=" * 55)
    cases_646 = [
        ([[1,2],[2,3],[3,4]], 2),
        ([[1,2],[7,8],[4,5]], 3),
    ]
    for pairs, exp in cases_646:
        r = find_longest_chain([p[:] for p in pairs])
        print(f"  {pairs} → chain length {r}  {'✓' if r==exp else '✗'}")
