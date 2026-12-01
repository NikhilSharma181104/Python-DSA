# ============================================================
# Grid DP Problems
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. Unique Paths  (LeetCode 62 - Medium)
# ----------------------------------------------------------
# Robot at (0,0), moves right or down only. Count paths to (m-1,n-1).
# dp[r][c] = dp[r-1][c] + dp[r][c-1]
# Base: first row and first column = 1 (only one way to reach them).
# Time: O(m*n)  Space: O(n) with optimisation
# ----------------------------------------------------------
def unique_paths(m: int, n: int) -> int:
    dp = [1] * n   # first row = all 1s
    for _ in range(1, m):
        for c in range(1, n):
            dp[c] += dp[c - 1]   # dp[c] = above + left
    return dp[n - 1]


# ----------------------------------------------------------
# 2. Unique Paths II  (LeetCode 63 - Medium)
# ----------------------------------------------------------
# Same as above but grid has obstacles (1 = blocked).
# If obstacle at (r,c): dp[r][c] = 0
# ----------------------------------------------------------
def unique_paths_with_obstacles(obstacle_grid: List[List[int]]) -> int:
    m, n = len(obstacle_grid), len(obstacle_grid[0])
    dp   = [0] * n
    dp[0] = 1 if obstacle_grid[0][0] == 0 else 0

    for r in range(m):
        for c in range(n):
            if obstacle_grid[r][c] == 1:
                dp[c] = 0      # blocked
            elif c > 0:
                dp[c] += dp[c - 1]

    return dp[n - 1]


# ----------------------------------------------------------
# 3. Minimum Path Sum  (LeetCode 64 - Medium)
# ----------------------------------------------------------
# Grid of non-negative ints. Find path (right/down only) from
# top-left to bottom-right with minimum sum.
# dp[r][c] = grid[r][c] + min(dp[r-1][c], dp[r][c-1])
# ----------------------------------------------------------
def min_path_sum(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    dp   = grid[0][:]   # first row: cumulative sum

    # Fill first row
    for c in range(1, n):
        dp[c] += dp[c - 1]

    for r in range(1, m):
        dp[0] += grid[r][0]   # first col: only from above
        for c in range(1, n):
            dp[c] = grid[r][c] + min(dp[c], dp[c - 1])
            #                        above   left

    return dp[n - 1]


# ----------------------------------------------------------
# 4. Dungeon Game  (LeetCode 174 - Hard)
# ----------------------------------------------------------
# Knight must reach princess at bottom-right with HP > 0 always.
# Rooms have negative (demon) or positive (magic) values.
# Find the minimum initial HP needed.
#
# Fill dp BACKWARDS from bottom-right — at each cell:
# dp[r][c] = min HP needed when entering cell (r, c)
# dp[r][c] = max(1, min(dp[r+1][c], dp[r][c+1]) - dungeon[r][c])
#   "at least 1 HP, subtract the room's effect from what we need next"
# ----------------------------------------------------------
def calculate_minimum_hp(dungeon: List[List[int]]) -> int:
    m, n = len(dungeon), len(dungeon[0])
    dp   = [[float("inf")] * (n + 1) for _ in range(m + 1)]

    # Sentinel: one row/col beyond the grid = 1 (need 1 HP to "exit")
    dp[m][n - 1] = dp[m - 1][n] = 1

    for r in range(m - 1, -1, -1):
        for c in range(n - 1, -1, -1):
            min_health_on_exit = min(dp[r + 1][c], dp[r][c + 1])
            dp[r][c] = max(1, min_health_on_exit - dungeon[r][c])

    return dp[0][0]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Unique Paths ===")
    for m, n, exp in [(3,7,28),(3,2,3),(7,3,28)]:
        r = unique_paths(m, n)
        print(f"  ({m}x{n}): {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Unique Paths II ===")
    g1 = [[0,0,0],[0,1,0],[0,0,0]]
    g2 = [[0,1],[0,0]]
    for g, exp in [(g1,2),(g2,1)]:
        r = unique_paths_with_obstacles(g)
        print(f"  grid: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Min Path Sum ===")
    g = [[1,3,1],[1,5,1],[4,2,1]]
    r = min_path_sum(g)
    print(f"  {r}  {'✓' if r==7 else '✗'}")

    print("\n=== Dungeon Game ===")
    d = [[-2,-3,3],[-5,-10,1],[10,30,-5]]
    r = calculate_minimum_hp(d)
    print(f"  {r}  {'✓' if r==7 else '✗'}")
