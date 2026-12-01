"""
Trapping Rain Water — Stack Approach
LeetCode 42 — https://leetcode.com/problems/trapping-rain-water/

Input:  [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6

Stack Approach:
  Valley pattern detect karo:
    left_wall > valley < right_wall
  Jab right wall mile → water = (min(walls) - valley) * width

Time: O(n), Space: O(n)
"""

def trap(height):
    """
    Monotonic Decreasing Stack:
    Valley ko pop karo jab bada element mile.
    left wall = new stack top, right wall = current element.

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
            bounded_h = min(height[left_idx], h) - height[valley_idx]
            width = i - left_idx - 1
            water += bounded_h * width

        stack.append(i)

    return water

print("--- Trapping Rain Water (Stack) ---")
print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))  # 6
print(trap([4,2,0,3,2,5]))               # 9
print(trap([3,0,2,0,4]))                 # 7
