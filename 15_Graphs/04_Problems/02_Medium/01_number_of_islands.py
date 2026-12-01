# ============================================================
# Number of Islands  (LeetCode 200 - Medium)
# ============================================================
# See 03_Patterns/01_Traversal/01_bfs_problems.py — BFS version.
# DFS version shown here.
# Time: O(m*n)  Space: O(m*n)
# ============================================================

from typing import List


def num_islands(grid: List[List[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"   # mark visited
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)
    return count


if __name__ == "__main__":
    grid = [["1","1","0","0","0"],
            ["1","1","0","0","0"],
            ["0","0","1","0","0"],
            ["0","0","0","1","1"]]
    print(num_islands(grid))   # 3
