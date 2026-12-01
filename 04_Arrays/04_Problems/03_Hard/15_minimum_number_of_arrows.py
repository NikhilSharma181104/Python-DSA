"""
Problem: Minimum Number of Arrows to Burst Balloons
Number: LeetCode #452
Link: https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/
Difficulty: Hard
Companies: Amazon, Google, Facebook, Microsoft
Pattern: Greedy + Sorting (Merge Intervals variant)

Balloons are [x_start, x_end]. Arrow at x bursts all balloons where x_start<=x<=x_end.
Find minimum arrows to burst all balloons.

Test Cases:
1. [[10,16],[2,8],[1,6],[7,12]]  -> 2
2. [[1,2],[3,4],[5,6],[7,8]]     -> 4  (no overlaps)
3. [[1,2],[2,3],[3,4],[4,5]]     -> 2  (touching = overlap)
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(n)
# Try shooting at every balloon's end, count how many it bursts,
# remove those, repeat. Greedy but with O(n) scan per arrow.
# ============================================================
def find_min_arrows_brute(points):
    if not points:
        return 0
    remaining = [list(p) for p in points]
    arrows = 0
    while remaining:
        arrows += 1
        # Shoot at end of first balloon
        pos = remaining[0][1]
        remaining = [p for p in remaining if not (p[0] <= pos <= p[1])]
    return arrows

# ============================================================
# BETTER — Sort by Start + Track Overlap Window
# Time: O(n log n) | Space: O(1)
# Improvement: sort by start. Track the minimum end of the current
# overlapping group. When next balloon doesn't overlap, fire an arrow.
# ============================================================
def find_min_arrows_start_sort(points):
    if not points:
        return 0
    points.sort()
    arrows = 1
    min_end = points[0][1]
    for start, end in points[1:]:
        if start <= min_end:
            min_end = min(min_end, end)   # Tighten overlap window
        else:
            arrows += 1
            min_end = end
    return arrows

# ============================================================
# OPTIMAL — Sort by End (Cleaner Greedy)
# Time: O(n log n) | Space: O(1)
# Improvement: sort by end coordinate. Shoot at the end of the first balloon.
# This arrow bursts all balloons starting <= current arrow position.
# When a balloon starts after the arrow, shoot a new one.
# Sorting by end gives the tightest possible arrow placement.
# ============================================================
def find_min_arrows(points):
    if not points:
        return 0
    points.sort(key=lambda x: x[1])   # Sort by end
    arrows = 1
    arrow_pos = points[0][1]
    for start, end in points[1:]:
        if start > arrow_pos:          # Not burst by last arrow
            arrows += 1
            arrow_pos = end
    return arrows


print(find_min_arrows([[10,16],[2,8],[1,6],[7,12]]))  # 2
print(find_min_arrows([[1,2],[3,4],[5,6],[7,8]]))      # 4
print(find_min_arrows([[1,2],[2,3],[3,4],[4,5]]))      # 2
