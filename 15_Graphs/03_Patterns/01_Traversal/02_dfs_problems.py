# ============================================================
# DFS Problems
# ============================================================

from typing import List, Optional


# ----------------------------------------------------------
# Problem 1: Max Area of Island  (LeetCode 695 - Medium)
# ----------------------------------------------------------
# Same grid as Number of Islands — return the size of the
# largest island instead of the count.
# Time: O(m*n)  Space: O(m*n) recursion
# ----------------------------------------------------------
def max_area_of_island(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])

    def dfs(r: int, c: int) -> int:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0   # mark visited
        return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)

    return max(dfs(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 1) or 0


# ----------------------------------------------------------
# Problem 2: Pacific Atlantic Water Flow  (LeetCode 417 - Medium)
# ----------------------------------------------------------
# Water flows from cell to adjacent cells with <= height.
# Find cells that can reach BOTH Pacific (top/left border)
# and Atlantic (bottom/right border).
# Reverse DFS from both oceans inward.
# Time: O(m*n)  Space: O(m*n)
# ----------------------------------------------------------
def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    rows, cols = len(heights), len(heights[0])
    pacific  = set()
    atlantic = set()

    def dfs(r: int, c: int, visited: set, prev_h: int) -> None:
        if (r, c) in visited or r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if heights[r][c] < prev_h:   # water can't flow uphill (in reverse)
            return
        visited.add((r, c))
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            dfs(r+dr, c+dc, visited, heights[r][c])

    # Pacific: top row + left col
    for c in range(cols): dfs(0, c, pacific,  heights[0][c])
    for r in range(rows): dfs(r, 0, pacific,  heights[r][0])
    # Atlantic: bottom row + right col
    for c in range(cols): dfs(rows-1, c, atlantic, heights[rows-1][c])
    for r in range(rows): dfs(r, cols-1, atlantic, heights[r][cols-1])

    return [[r, c] for r in range(rows) for c in range(cols)
            if (r, c) in pacific and (r, c) in atlantic]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    grid = [[0,0,1,0,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,0,0]]
    print("Max island area:", max_area_of_island(grid))   # 9

    heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
    print("Pacific-Atlantic:", pacific_atlantic(heights))
