"""
Flood Fill Algorithm
LeetCode 733 — https://leetcode.com/problems/flood-fill/

Paint a connected region starting from a source cell.
Used in: MS Paint bucket fill, image processing, island problems.

Input:
  image = [[1,1,1],[1,1,0],[1,0,1]]
  sr=1, sc=1, color=2
Output:
  [[2,2,2],[2,2,0],[2,0,1]]

Approach: BFS or DFS from source cell.
  Paint cells with same original color → change to new color.

Time: O(m×n), Space: O(m×n) recursion/queue
"""

from collections import deque

# ============================================
# DFS (Recursive)
# ============================================

def flood_fill_dfs(image, sr, sc, color):
    """
    Source cell ka original color note karo.
    DFS se saare connected same-color cells ko paint karo.

    Time: O(m×n), Space: O(m×n) call stack
    """
    original = image[sr][sc]
    if original == color:
        return image   # already the target color

    def dfs(r, c):
        if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
            return
        if image[r][c] != original:
            return
        image[r][c] = color   # paint
        dfs(r-1, c); dfs(r+1, c)
        dfs(r, c-1); dfs(r, c+1)

    dfs(sr, sc)
    return image


# ============================================
# BFS (Iterative)
# ============================================

def flood_fill_bfs(image, sr, sc, color):
    """
    BFS with deque — level-by-level flood fill.
    Time: O(m×n), Space: O(m×n) queue
    """
    original = image[sr][sc]
    if original == color:
        return image

    rows, cols = len(image), len(image[0])
    queue = deque([(sr, sc)])
    image[sr][sc] = color

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols and image[nr][nc] == original:
                image[nr][nc] = color
                queue.append((nr, nc))

    return image


# ============================================
# TESTS
# ============================================

print("--- Flood Fill (DFS) ---")
img = [[1,1,1],[1,1,0],[1,0,1]]
result = flood_fill_dfs(img, 1, 1, 2)
for row in result: print(" ", row)
# [[2,2,2],[2,2,0],[2,0,1]]

print("\n--- Flood Fill (BFS) ---")
img2 = [[0,0,0],[0,0,0]]
result2 = flood_fill_bfs(img2, 0, 0, 2)
for row in result2: print(" ", row)
# [[2,2,2],[2,2,2]]

print("\n--- No change needed (same color) ---")
img3 = [[0,0,0],[0,0,0]]
result3 = flood_fill_dfs(img3, 0, 0, 0)
print("Same color → no change:", result3 == [[0,0,0],[0,0,0]])
