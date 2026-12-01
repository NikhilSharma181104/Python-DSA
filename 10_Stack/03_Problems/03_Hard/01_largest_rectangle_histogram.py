"""
Largest Rectangle in Histogram
LeetCode 84 — https://leetcode.com/problems/largest-rectangle-in-histogram/

Input:  [2, 1, 5, 6, 2, 3]
Output: 10  (5*2 rectangle using bars at index 2 and 3)

Approach: Monotonic Increasing Stack
- Jab chota bar mile → popped bar ki max width calculate karo
- Width = current_index - stack_top - 1

Time: O(n)
Space: O(n)
"""

# ============================================
# BRUTE FORCE
# Time: O(n²), Space: O(1)
# ============================================

def largest_rectangle_brute(heights):
    n = len(heights)
    max_area = 0
    for i in range(n):
        min_h = heights[i]
        for j in range(i, n):
            min_h = min(min_h, heights[j])
            max_area = max(max_area, min_h * (j - i + 1))
    return max_area


# ============================================
# OPTIMAL: MONOTONIC STACK
# Time: O(n), Space: O(n)
# ============================================

def largest_rectangle(heights):
    """
    Monotonic Increasing Stack (stores indices):

    Jab heights[i] < heights[stack[-1]]:
      → popped bar ke liye max rectangle calculate karo
      → height = heights[popped]
      → width = i - stack[-1] - 1  (agar stack nonempty)
              = i                   (agar stack empty)

    Sentinel trick: heights list ke end mein 0 add karo →
    loop ke baad saare remaining bars process ho jayein.

    Time: O(n), Space: O(n)
    """
    stack = []   # monotonic increasing stack of indices
    max_area = 0
    heights = heights + [0]   # sentinel to flush remaining bars

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1 if stack else i
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


# ============================================
# TRACE
# ============================================

print("--- Trace: [2,1,5,6,2,3] ---")
heights = [2, 1, 5, 6, 2, 3]
stack = []
max_area = 0
extended = heights + [0]

for i, h in enumerate(extended):
    print(f"  i={i}, h={h}, stack={stack}", end="")
    while stack and extended[stack[-1]] > h:
        popped = stack.pop()
        height = extended[popped]
        width = i - stack[-1] - 1 if stack else i
        area = height * width
        max_area = max(max_area, area)
        print(f" → pop[{popped}]: h={height}, w={width}, area={area}", end="")
    stack.append(i)
    print()
print(f"  Max area: {max_area}")


# ============================================
# TESTS
# ============================================

print("\n--- Largest Rectangle in Histogram ---")
print(largest_rectangle([2, 1, 5, 6, 2, 3]))   # 10
print(largest_rectangle([2, 4]))                # 4
print(largest_rectangle([1]))                   # 1
print(largest_rectangle([2, 2]))                # 4
print(largest_rectangle([6, 2, 5, 4, 5, 1, 6]))# 12

print("\n--- Brute Force Verify ---")
print(largest_rectangle_brute([2, 1, 5, 6, 2, 3]))  # 10
