"""
Trapping Rain Water
LeetCode 42 — https://leetcode.com/problems/trapping-rain-water/

Input:  [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6

Har position pe water = min(max_left, max_right) - height[i]

Three approaches:
1. Prefix/Suffix Arrays — O(n) time, O(n) space
2. Two Pointers       — O(n) time, O(1) space ← optimal
3. Monotonic Stack    — O(n) time, O(n) space  ← stack approach
"""

# ============================================
# APPROACH 1: PREFIX/SUFFIX ARRAYS
# Time: O(n), Space: O(n)
# ============================================

def trap_prefix_suffix(height):
    n = len(height)
    if n == 0: return 0

    max_left  = [0] * n
    max_right = [0] * n

    for i in range(1, n):
        max_left[i] = max(max_left[i-1], height[i-1])
    for i in range(n-2, -1, -1):
        max_right[i] = max(max_right[i+1], height[i+1])

    water = 0
    for i in range(n):
        water_at_i = min(max_left[i], max_right[i]) - height[i]
        if water_at_i > 0:
            water += water_at_i

    return water


# ============================================
# APPROACH 2: TWO POINTERS
# Time: O(n), Space: O(1) ← OPTIMAL
# ============================================

def trap_two_pointer(height):
    """
    Left pointer se max_left, right pointer se max_right track karo.
    Smaller side process karo — guaranteed bounded.

    Time: O(n), Space: O(1)
    """
    if not height: return 0

    left, right = 0, len(height) - 1
    max_left = max_right = 0
    water = 0

    while left < right:
        if height[left] <= height[right]:
            if height[left] >= max_left:
                max_left = height[left]
            else:
                water += max_left - height[left]
            left += 1
        else:
            if height[right] >= max_right:
                max_right = height[right]
            else:
                water += max_right - height[right]
            right -= 1

    return water


# ============================================
# APPROACH 3: MONOTONIC STACK
# Time: O(n), Space: O(n)
# ============================================

def trap_stack(height):
    """
    Monotonic Decreasing Stack:
    Valley pattern detect karo:
      bar1 (left wall) > valley > bar2 (right wall)

    Jab bada bar mile:
      valley pop karo, left wall = stack top
      water = (min(left_wall, right_wall) - valley_height) * width

    Time: O(n), Space: O(n)
    """
    stack = []
    water = 0

    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            valley_idx = stack.pop()
            if not stack:
                break
            left_idx = stack[-1]
            bounded_height = min(height[left_idx], h) - height[valley_idx]
            width = i - left_idx - 1
            water += bounded_height * width
        stack.append(i)

    return water


# ============================================
# TESTS
# ============================================

print("--- Trapping Rain Water ---")
h = [0,1,0,2,1,0,1,3,2,1,2,1]
print("Prefix/Suffix:", trap_prefix_suffix(h))   # 6
print("Two Pointer:  ", trap_two_pointer(h))      # 6
print("Stack:        ", trap_stack(h))            # 6

h2 = [4, 2, 0, 3, 2, 5]
print("\n[4,2,0,3,2,5]:")
print("Prefix/Suffix:", trap_prefix_suffix(h2))  # 9
print("Two Pointer:  ", trap_two_pointer(h2))     # 9
print("Stack:        ", trap_stack(h2))           # 9
