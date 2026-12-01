"""
Problem: Trapping Rain Water
Number: LeetCode #42
Link: https://leetcode.com/problems/trapping-rain-water/
Difficulty: Hard
Companies: Amazon, Google, Facebook, Microsoft, Apple
Pattern: Two Pointers / Prefix-Suffix Max

Test Cases:
1. [0,1,0,2,1,0,1,3,2,1,2,1]  -> 6
2. [4,2,0,3,2,5]               -> 9
3. [3,0,2,0,4]                 -> 7
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each bar, scan left and right to find max heights
# water[i] = min(max_left, max_right) - height[i]
# ============================================================
def trap_brute(height):
    n = len(height)
    water = 0
    for i in range(n):
        left_max  = max(height[:i+1])   # O(n) scan left
        right_max = max(height[i:])     # O(n) scan right
        water += min(left_max, right_max) - height[i]
    return water

# ============================================================
# BETTER — Prefix/Suffix Arrays
# Time: O(n) | Space: O(n)
# Improvement: precompute left_max[] and right_max[] in two passes.
# Then compute water in a third pass. Eliminates repeated scanning.
# ============================================================
def trap_prefix_suffix(height):
    n = len(height)
    left_max  = [0] * n
    right_max = [0] * n

    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i-1], height[i])

    right_max[n-1] = height[n-1]
    for i in range(n-2, -1, -1):
        right_max[i] = max(right_max[i+1], height[i])

    return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))

# ============================================================
# OPTIMAL — Two Pointers
# Time: O(n) | Space: O(1)
# Improvement: eliminate the two auxiliary arrays.
# Process the side with the smaller max height — its water is fully
# bounded by the taller side. Single pass, two pointers.
# ============================================================
def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1

    return water


print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))  # 6
print(trap([4,2,0,3,2,5]))               # 9
print(trap([3,0,2,0,4]))                 # 7
