"""
Problem: Largest Rectangle in Histogram
Number: LeetCode #84
Link: https://leetcode.com/problems/largest-rectangle-in-histogram/
Difficulty: Hard
Companies: Amazon, Google, Facebook, Microsoft, Apple
Pattern: Monotonic Stack

Given bar heights, find the largest rectangle that can be formed.
For each bar, the rectangle extends left/right as long as bars are >= its height.

Test Cases:
1. [2,1,5,6,2,3]  -> 10  (bars 5,6 with height 5 → 5×2)
2. [2,4]          -> 4
3. [1,1,1,1]      -> 4
"""

def largest_rectangle(heights):
    """
    Monotonic increasing stack: for each bar, when a shorter bar arrives,
    pop and compute area using the popped bar as the height.
    Width = current index - stack top index - 1 (or full width if stack empty).
    Time:  O(n)  — each bar pushed and popped at most once
    Space: O(n)  — stack holds at most n indices
    """
    stack = []   # indices, increasing by height
    max_area = 0
    n = len(heights)

    for i in range(n + 1):
        curr_height = heights[i] if i < n else 0   # Sentinel 0 flushes stack

        while stack and heights[stack[-1]] > curr_height:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area


def largest_rectangle_brute(heights):
    """
    For each pair (i, j), find min height in range and compute area.
    Time:  O(n²)  — O(n²) pairs, O(1) min tracking per step
    Space: O(1)   — no extra data structures
    """
    n = len(heights)
    max_area = 0

    for i in range(n):
        min_h = heights[i]
        for j in range(i, n):
            min_h = min(min_h, heights[j])
            max_area = max(max_area, min_h * (j - i + 1))

    return max_area


print(largest_rectangle([2, 1, 5, 6, 2, 3]))  # 10
print(largest_rectangle([2, 4]))               # 4
print(largest_rectangle([1, 1, 1, 1]))         # 4
