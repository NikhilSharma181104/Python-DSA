"""
Minimum Path Sum - Find path with minimum sum from top-left to bottom-right

LeetCode 64: https://leetcode.com/problems/minimum-path-sum/
Difficulty: Medium
Companies: Amazon, Google, Microsoft
Time: O(m x n), Space: O(1) in-place
"""

def min_path_sum(grid):
    """
    DP in-place: modify grid to store min sum to reach each cell
    dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]

    Time: O(m x n), Space: O(1)
    """
    rows, cols = len(grid), len(grid[0])

    # First row: can only come from left
    for j in range(1, cols):
        grid[0][j] += grid[0][j-1]

    # First column: can only come from above
    for i in range(1, rows):
        grid[i][0] += grid[i-1][0]

    # Fill rest
    for i in range(1, rows):
        for j in range(1, cols):
            grid[i][j] += min(grid[i-1][j], grid[i][j-1])

    return grid[rows-1][cols-1]

import copy

grid1 = [[1,3,1],[1,5,1],[4,2,1]]
print("Grid:")
for row in grid1:
    print(row)
print(f"\nMin path sum: {min_path_sum(copy.deepcopy(grid1))}")

grid2 = [[1,2,3],[4,5,6]]
print(f"\nMin path sum: {min_path_sum(copy.deepcopy(grid2))}")

print("\n[+] Minimum path sum complete!")
