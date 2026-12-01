"""
Largest Rectangle in Histogram
LeetCode 84 — https://leetcode.com/problems/largest-rectangle-in-histogram/

Input:  [2, 1, 5, 6, 2, 3]
Output: 10

Approach: Monotonic Increasing Stack + Sentinel
Time: O(n), Space: O(n)
"""

def largest_rectangle(heights):
    """
    Increasing stack mein indices store karo.
    Jab chota bar mile:
      - Pop karo, height = popped bar ki height
      - Width = current_index - new_stack_top - 1  (ya just i agar empty)
      - Area = height * width

    Sentinel [0] at end flush karta hai saare remaining bars.

    Time: O(n), Space: O(n)
    """
    stack = []
    max_area = 0
    heights = heights + [0]   # sentinel

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1 if stack else i
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area

print("--- Largest Rectangle in Histogram ---")
print(largest_rectangle([2, 1, 5, 6, 2, 3]))   # 10
print(largest_rectangle([2, 4]))                # 4
print(largest_rectangle([6, 2, 5, 4, 5, 1, 6]))# 12
print(largest_rectangle([1, 1]))                # 2
