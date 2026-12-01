"""
Container With Most Water
LeetCode 11: https://leetcode.com/problems/container-with-most-water/
Difficulty: Medium

Find two lines that together with x-axis forms container holding most water.

Test Cases:
1. height=[1,8,6,2,5,4,8,3,7]  -> 49
2. height=[1,1]                 -> 1
3. height=[4,3,2,1,4]           -> 16
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every pair of lines, compute water, track maximum
# ============================================================
def max_area_brute(height):
    max_water = 0
    n = len(height)
    for i in range(n):
        for j in range(i+1, n):
            water = min(height[i], height[j]) * (j - i)
            max_water = max(max_water, water)
    return max_water

# ============================================================
# OPTIMAL — Two Pointers
# Time: O(n) | Space: O(1)
# Improvement: start from widest container (both ends).
# Moving the taller line inward can only decrease width without
# increasing height → can never improve. So always move the shorter line.
# This greedy choice eliminates all suboptimal pairs in O(n).
# ============================================================
def max_area(height):
    left, right = 0, len(height) - 1
    max_water = 0

    while left < right:
        water = min(height[left], height[right]) * (right - left)
        max_water = max(max_water, water)

        if height[left] < height[right]:
            left += 1    # Shorter line moved — only way to possibly improve
        else:
            right -= 1

    return max_water


print(max_area([1,8,6,2,5,4,8,3,7]))  # 49
print(max_area([1,1]))                  # 1
print(max_area([4,3,2,1,4]))            # 16
