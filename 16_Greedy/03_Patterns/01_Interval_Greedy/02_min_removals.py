# ============================================================
# Interval Greedy — Min Removals & Arrow Shots (Quick Reference)
# ============================================================
# This top-level file provides a concise side-by-side reference
# for the two core "removal" problems.
# Full implementations with all variants are in:
#   03_Minimum_Removals/01_minimum_removals.py
#   02_Non_overlapping_Intervals/01_non_overlapping.py
# ============================================================
#
# LC 435: Erase Overlap Intervals
#   → min intervals to remove so none overlap
#   → sort by end; keep ≥ last_end; answer = total - kept
#   → touching (start == last_end) is NOT overlapping
#
# LC 452: Minimum Arrows to Burst Balloons
#   → min arrows to burst all balloons
#   → sort by end; arrow at balloon's end_pos
#   → new arrow only if start > arrow_pos (STRICT)
#   → note: LC 435 uses >=, LC 452 uses >  ← key difference
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List


# ----------------------------------------------------------
# LC 435: Erase Overlap Intervals  (Medium)
# ----------------------------------------------------------
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """
    Return minimum number of intervals to remove so none overlap.
    Touching intervals [1,2],[2,3] do NOT overlap.

    >>> erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])
    1
    >>> erase_overlap_intervals([[1,2],[1,2],[1,2]])
    2
    >>> erase_overlap_intervals([[1,2],[2,3]])
    0
    """
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])     # sort by end
    keep, last_end = 1, intervals[0][1]
    for start, end in intervals[1:]:
        if start >= last_end:               # non-overlapping (>=, not >)
            keep    += 1
            last_end = end
    return len(intervals) - keep


# ----------------------------------------------------------
# LC 452: Minimum Arrows to Burst Balloons  (Medium)
# ----------------------------------------------------------
def find_min_arrow_shots(points: List[List[int]]) -> int:
    """
    Return minimum arrows to burst all balloons.
    An arrow at x bursts balloon [s,e] if s <= x <= e.
    Touching balloons DO share an arrow (arrow at end covers both).

    >>> find_min_arrow_shots([[10,16],[2,8],[1,6],[7,12]])
    2
    >>> find_min_arrow_shots([[1,2],[3,4],[5,6],[7,8]])
    4
    >>> find_min_arrow_shots([[1,2],[2,3],[3,4],[4,5]])
    2
    >>> find_min_arrow_shots([[-2147483646,-2147483645],[2147483646,2147483647]])
    2
    """
    if not points:
        return 0
    points.sort(key=lambda x: x[1])        # sort by right edge
    arrows, arrow_pos = 1, points[0][1]
    for start, end in points[1:]:
        if start > arrow_pos:               # strict: new group needed
            arrows   += 1
            arrow_pos = end
    return arrows


# ----------------------------------------------------------
# Side-by-side comparison: the ONE difference
# ----------------------------------------------------------
def compare() -> None:
    ivs = [[1, 2], [2, 3], [3, 4], [4, 5]]
    # LC 435: [2,3] starts AT 2 which equals last_end=2 → non-overlapping → keep
    #         max_keep = 4, removals = 0
    # LC 452: [2,3] starts AT 2 > arrow_pos=2? No! 2 > 2 is False → same arrow
    #         groups = 2  (arrow at 2 covers [1,2],[2,3]; arrow at 5 covers [3,4],[4,5])
    # Hmm, let's recount:
    #   sort by end: [1,2],[2,3],[3,4],[4,5]
    #   arrow at 2: covers [1,2] and [2,3] (start=2 NOT > 2 → same group)
    #   [3,4]: start=3 > 2 → new arrow at 4
    #   [4,5]: start=4 NOT > 4 → same arrow
    #   total: 2 arrows
    lc435 = erase_overlap_intervals([x[:] for x in ivs])
    lc452 = find_min_arrow_shots([x[:] for x in ivs])
    print(f"  {ivs}")
    print(f"  LC 435 removals  : {lc435}  (touching = non-overlapping, >= used)")
    print(f"  LC 452 arrows    : {lc452}  (touching = same group,      >  used)")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 435 — Erase Overlap Intervals")
    print("=" * 55)
    cases_435 = [
        ([[1,2],[2,3],[3,4],[1,3]], 1),
        ([[1,2],[1,2],[1,2]],       2),
        ([[1,2],[2,3]],             0),
        ([[1,100],[11,22],[1,11],[2,12]], 2),
    ]
    for ivs, exp in cases_435:
        r = erase_overlap_intervals([x[:] for x in ivs])
        print(f"  {ivs} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 452 — Minimum Arrow Shots")
    print("=" * 55)
    cases_452 = [
        ([[10,16],[2,8],[1,6],[7,12]], 2),
        ([[1,2],[3,4],[5,6],[7,8]],    4),
        ([[1,2],[2,3],[3,4],[4,5]],    2),
        ([[1,2]],                      1),
    ]
    for pts, exp in cases_452:
        r = find_min_arrow_shots([p[:] for p in pts])
        print(f"  {pts} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("Key Difference: >= vs >")
    print("=" * 55)
    compare()
