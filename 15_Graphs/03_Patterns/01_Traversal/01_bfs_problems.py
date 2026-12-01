# ============================================================
# BFS Problems
# ============================================================

from collections import deque
from typing import List


# ----------------------------------------------------------
# Problem 1: Number of Islands  (LeetCode 200 - Medium)
# ----------------------------------------------------------
# Grid of '1' (land) and '0' (water).
# Count number of islands (connected groups of land).
# BFS: from each unvisited '1', flood-fill the island.
# Time: O(m*n)  Space: O(min(m,n)) queue
# ----------------------------------------------------------
def num_islands(grid: List[List[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def bfs(r: int, c: int) -> None:
        queue = deque([(r, c)])
        grid[r][c] = "0"   # mark visited
        while queue:
            row, col = queue.popleft()
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr, nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    grid[nr][nc] = "0"
                    queue.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                bfs(r, c)
    return count


# ----------------------------------------------------------
# Problem 2: Rotting Oranges  (LeetCode 994 - Medium)
# ----------------------------------------------------------
# Grid: 0=empty, 1=fresh, 2=rotten.
# Each minute, rotten oranges spread to adjacent fresh ones.
# Return min minutes until no fresh remain, or -1 if impossible.
# Multi-source BFS: start from all rotten oranges simultaneously.
# Time: O(m*n)  Space: O(m*n)
# ----------------------------------------------------------
def oranges_rotting(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    queue  = deque()
    fresh  = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))   # (row, col, time)
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    time = 0
    while queue:
        r, c, t = queue.popleft()
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                time = t + 1
                queue.append((nr, nc, t + 1))

    return time if fresh == 0 else -1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    grid1 = [["1","1","0","0"],
             ["1","1","0","0"],
             ["0","0","1","0"],
             ["0","0","0","1"]]
    print("Islands:", num_islands(grid1))   # 3

    grid2 = [[2,1,1],[1,1,0],[0,1,1]]
    print("Oranges:", oranges_rotting(grid2))   # 4

    grid3 = [[2,1,1],[0,1,1],[1,0,1]]
    print("Oranges (impossible):", oranges_rotting(grid3))   # -1
