# ============================================================
# Minimum Number of Arrows to Burst Balloons  (LeetCode 452 - Medium)
# ============================================================
# See 03_Patterns/01_Interval_Greedy for full explanation.
#
# Balloons at [x_start, x_end]. Arrow at position x bursts all
# balloons where x_start <= x <= x_end.
# Find minimum arrows to burst all balloons.
#
# Key: touching balloons SHARE an arrow (≠ LC 435 where touching = ok).
# Sort by right edge. Fire arrow at first balloon's right edge.
# Start new arrow only when next balloon's start > arrow position (strict >).
#
# points = [[10,16],[2,8],[1,6],[7,12]]
# Sort by end: [1,6],[2,8],[7,12],[10,16]
# Arrow at 6: bursts [1,6] and [2,8] (2≤6≤8)
# [7,12]: start=7 > 6 → new arrow at 12
# [10,16]: start=10 ≤ 12 → burst
# Answer: 2
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List


def find_min_arrow_shots(points: List[List[int]]) -> int:
    """
    >>> find_min_arrow_shots([[10,16],[2,8],[1,6],[7,12]])
    2
    >>> find_min_arrow_shots([[1,2],[3,4],[5,6],[7,8]])
    4
    >>> find_min_arrow_shots([[1,2],[2,3],[3,4],[4,5]])
    2
    >>> find_min_arrow_shots([[1,2]])
    1
    """
    if not points:
        return 0
    points.sort(key=lambda x: x[1])
    arrows    = 1
    arrow_pos = points[0][1]
    for s, e in points[1:]:
        if s > arrow_pos:          # strict: need a new arrow
            arrows   += 1
            arrow_pos = e
    return arrows


if __name__ == "__main__":
    cases = [
        ([[10,16],[2,8],[1,6],[7,12]], 2),
        ([[1,2],[3,4],[5,6],[7,8]],    4),
        ([[1,2],[2,3],[3,4],[4,5]],    2),
        ([[1,2]],                      1),
        ([[-2147483646,-2147483645],[2147483646,2147483647]], 2),
    ]
    for pts, exp in cases:
        r = find_min_arrow_shots([p[:] for p in pts])
        print(f"  {pts} → {r} arrows  {'✓' if r==exp else '✗'}")
