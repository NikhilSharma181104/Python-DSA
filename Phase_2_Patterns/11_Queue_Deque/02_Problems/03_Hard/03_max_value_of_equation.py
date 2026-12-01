"""
Max Value of Equation
LeetCode 1499 — https://leetcode.com/problems/max-value-of-equation/

Points sorted by x. Find max yi + yj + |xi - xj| where xj - xi <= k.
Since points sorted and xj >= xi: |xi-xj| = xj - xi.
So: yi + yj + xj - xi = (yi - xi) + (yj + xj)

Maximize (yi - xi) over all valid previous points i.
Use monotonic deque: stores (yi - xi, xi), decreasing by value.

Input:  points=[[1,3],[2,0],[5,10],[6,-10]], k=1
Output: 4

Time: O(n), Space: O(n)
"""

from collections import deque

def find_max_value_of_equation(points, k):
    """
    Deque stores (yi - xi, xi) pairs, decreasing by yi - xi.
    For each j:
      1. Remove points where xj - xi > k (out of window)
      2. Compute: deque front + (yj + xj)
      3. Maintain deque: remove smaller yi-xi values from rear
      4. Push current (yj - xj, xj)

    Time: O(n), Space: O(n)
    """
    dq = deque()   # (value = yi-xi, x_coord = xi)
    max_val = float('-inf')

    for xj, yj in points:
        # Remove out-of-window (xj - xi > k)
        while dq and xj - dq[0][1] > k:
            dq.popleft()

        # Current answer with best previous i
        if dq:
            max_val = max(max_val, dq[0][0] + yj + xj)

        # Maintain decreasing deque (yi - xi values)
        curr_val = yj - xj
        while dq and dq[-1][0] <= curr_val:
            dq.pop()
        dq.append((curr_val, xj))

    return max_val

print("--- Max Value of Equation ---")
print(find_max_value_of_equation([[1,3],[2,0],[5,10],[6,-10]], 1))   # 4
print(find_max_value_of_equation([[0,0],[3,0],[9,2]], 3))            # 3
