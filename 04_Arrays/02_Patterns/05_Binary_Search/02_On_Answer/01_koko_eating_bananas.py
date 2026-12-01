"""
Koko Eating Bananas
LeetCode 875: https://leetcode.com/problems/koko-eating-bananas/
Difficulty: Medium

Find minimum eating speed k so Koko can eat all bananas in h hours.

Test Cases:
1. piles=[3,6,7,11], h=8       -> 4
2. piles=[30,11,23,4,20], h=5  -> 30
3. piles=[30,11,23,4,20], h=6  -> 23
"""

import math

# ============================================================
# BRUTE FORCE
# Time: O(max_pile * n) | Space: O(1)
# Try every speed from 1 to max(piles), return first that works
# ============================================================
def min_eating_speed_brute(piles, h):
    for speed in range(1, max(piles) + 1):
        hours = sum(math.ceil(p / speed) for p in piles)
        if hours <= h:
            return speed
    return max(piles)

# ============================================================
# OPTIMAL — Binary Search on Answer
# Time: O(n log(max_pile)) | Space: O(1)
# Improvement: the answer space [1, max(piles)] is monotonic —
# if speed k works, k+1 also works. Binary search finds the minimum
# valid speed in O(log(max_pile)) iterations instead of linear scan.
# ============================================================
def min_eating_speed(piles, h):
    def can_finish(speed):
        return sum(math.ceil(p / speed) for p in piles) <= h

    left, right = 1, max(piles)

    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid         # Valid — try slower
        else:
            left = mid + 1      # Too slow — need faster

    return left


print(min_eating_speed([3,6,7,11], 8))        # 4
print(min_eating_speed([30,11,23,4,20], 5))   # 30
print(min_eating_speed([30,11,23,4,20], 6))   # 23
