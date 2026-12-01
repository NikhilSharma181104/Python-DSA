"""
01 Matrix — Distance to Nearest 0
LeetCode 542 — https://leetcode.com/problems/01-matrix/

Input:
  [[0,0,0],
   [0,1,0],
   [1,1,1]]

Output:
  [[0,0,0],
   [0,1,0],
   [1,2,1]]

Approach: Multi-Source BFS from all 0s simultaneously
Time: O(m*n), Space: O(m*n)
"""

from collections import deque

def update_matrix(mat):
    rows, cols = len(mat), len(mat[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    queue = deque()

    # All 0s as sources with distance 0
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))

    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        pass  # defined below

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols and dist[nr][nc] > dist[r][c]+1:
                dist[nr][nc] = dist[r][c]+1
                queue.append((nr, nc))

    return dist

print("--- 01 Matrix ---")
print(update_matrix([[0,0,0],[0,1,0],[1,1,1]]))
# [[0,0,0],[0,1,0],[1,2,1]]
print(update_matrix([[0,1,1],[1,1,1],[1,1,0]]))
# [[0,1,2],[1,2,1],[2,1,0]]
