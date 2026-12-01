"""
Problem: Largest Rectangle in Histogram
Number: LeetCode #84
Link: https://leetcode.com/problems/largest-rectangle-in-histogram/
Difficulty: Hard
Companies: Amazon, Google, Facebook, Microsoft, Apple
Pattern: Monotonic Stack

Given bar heights, find the area of the largest rectangle in the histogram.

Test Cases:
1. [2,1,5,6,2,3]    -> 10
2. [2,4]            -> 4
3. [6,2,5,4,5,1,6]  -> 12
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For every pair (i, j), the rectangle height = min(heights[i..j]).
# Try all pairs, compute area = min_height * width.
# ============================================================
def largest_rectangle_brute(heights):
    max_area = 0
    n = len(heights)
    for i in range(n):
        min_h = heights[i]
        for j in range(i, n):
            min_h = min(min_h, heights[j])
            max_area = max(max_area, min_h * (j - i + 1))
    return max_area

# ============================================================
# BETTER — Divide and Conquer
# Time: O(n log n) avg, O(n²) worst | Space: O(log n) stack
# Improvement: split at the minimum height bar. The rectangle spanning
# the full range uses min_height. Recurse on left and right halves.
# ============================================================
def largest_rectangle_divide(heights):
    def helper(left, right):
        if left > right:
            return 0
        min_idx = left
        for i in range(left, right + 1):
            if heights[i] < heights[min_idx]:
                min_idx = i
        span_area  = heights[min_idx] * (right - left + 1)
        left_area  = helper(left, min_idx - 1)
        right_area = helper(min_idx + 1, right)
        return max(span_area, left_area, right_area)
    return helper(0, len(heights) - 1)

# ============================================================
# OPTIMAL — Monotonic Stack
# Time: O(n) | Space: O(n)
# Improvement: maintain a stack of indices in increasing height order.
# When a shorter bar is encountered, pop and compute area for each popped bar.
# Width = distance to the previous stack element.
# Each bar is pushed and popped exactly once → O(n) total.
# ============================================================
def largest_rectangle(heights):
    stack = []   # Indices, increasing by height
    max_area = 0
    heights = heights + [0]   # Sentinel 0 flushes remaining stack at end

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width  = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


print(largest_rectangle([2, 1, 5, 6, 2, 3]))    # 10
print(largest_rectangle([2, 4]))                  # 4
print(largest_rectangle([6, 2, 5, 4, 5, 1, 6]))  # 12
