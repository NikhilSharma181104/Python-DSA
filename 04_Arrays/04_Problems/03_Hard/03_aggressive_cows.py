"""
Problem: Aggressive Cows
Number: SPOJ AGGRCOW
Link: https://www.spoj.com/problems/AGGRCOW/
Also on GFG: https://www.geeksforgeeks.org/aggressive-cows/
Difficulty: Hard
Companies: Google, Amazon, Flipkart
Pattern: Binary Search on Answer + Greedy

Test Cases:
1. positions=[1,2,4,8,9], cows=3    -> 3
2. positions=[1,2,3,4,5], cows=2    -> 4
3. positions=[0,3,4,7,10,9], cows=4 -> 3
"""

# ============================================================
# BRUTE FORCE
# Time: O(max_dist * n) | Space: O(1)
# Try every possible minimum distance from 1 to max_dist
# ============================================================
def can_place(positions, cows, min_dist):
    count = 1
    last = positions[0]
    for i in range(1, len(positions)):
        if positions[i] - last >= min_dist:
            count += 1
            last = positions[i]
            if count == cows: return True
    return count >= cows

def aggressive_cows_brute(positions, cows):
    positions.sort()
    max_dist = positions[-1] - positions[0]
    result = 0
    for dist in range(1, max_dist + 1):
        if can_place(positions, cows, dist):
            result = dist
        else:
            break   # Monotonic — once it fails, larger distances also fail
    return result

# ============================================================
# OPTIMAL — Binary Search on Answer
# Time: O(n log(max_dist)) | Space: O(1)
# Improvement: answer space [1, max_dist] is monotonic —
# if distance d is achievable, d-1 is also achievable.
# Binary search finds the maximum achievable d in O(log D) iterations.
# ============================================================
def aggressive_cows(positions, cows):
    positions.sort()
    left, right = 1, positions[-1] - positions[0]
    result = 0

    while left <= right:
        mid = (left + right) // 2
        if can_place(positions, cows, mid):
            result = mid
            left = mid + 1    # Valid — try larger distance
        else:
            right = mid - 1   # Too large — reduce

    return result


print(aggressive_cows([1,2,4,8,9], 3))       # 3
print(aggressive_cows([1,2,3,4,5], 2))       # 4
print(aggressive_cows([0,3,4,7,10,9], 4))    # 3
