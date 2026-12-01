"""
Unique Paths - Count paths from top-left to bottom-right

LeetCode 62: https://leetcode.com/problems/unique-paths/
Difficulty: Medium
Companies: Amazon, Google, Microsoft, Facebook
Time: O(m x n), Space: O(m x n) or O(n)
"""

def unique_paths(m, n):
    """
    DP: dp[i][j] = paths to reach (i,j)
    dp[i][j] = dp[i-1][j] + dp[i][j-1]

    Time: O(m x n), Space: O(m x n)
    """
    dp = [[1] * n for _ in range(m)]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]

    return dp[m-1][n-1]

def unique_paths_optimized(m, n):
    """
    Space optimized: only keep one row
    Time: O(m x n), Space: O(n)
    """
    dp = [1] * n
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[n-1]

print(f"Unique paths 3x7: {unique_paths(3, 7)}")
print(f"Unique paths 3x2: {unique_paths(3, 2)}")
print(f"Optimized 3x7: {unique_paths_optimized(3, 7)}")

# ============================================
# UNIQUE PATHS II (with obstacles)
# ============================================

def unique_paths_with_obstacles(grid):
    """
    LeetCode 63: https://leetcode.com/problems/unique-paths-ii/
    0 = free, 1 = obstacle
    Time: O(m x n), Space: O(1) in-place
    """
    rows, cols = len(grid), len(grid[0])

    if grid[0][0] == 1:
        return 0

    grid[0][0] = 1

    # First column
    for i in range(1, rows):
        grid[i][0] = grid[i-1][0] if grid[i][0] == 0 else 0

    # First row
    for j in range(1, cols):
        grid[0][j] = grid[0][j-1] if grid[0][j] == 0 else 0

    # Fill rest
    for i in range(1, rows):
        for j in range(1, cols):
            if grid[i][j] == 0:
                grid[i][j] = grid[i-1][j] + grid[i][j-1]
            else:
                grid[i][j] = 0

    return grid[rows-1][cols-1]

grid = [[0,0,0],[0,1,0],[0,0,0]]
print(f"\nUnique paths with obstacle: {unique_paths_with_obstacles(grid)}")

print("\n[+] Unique paths complete!")
