"""
Walls and Gates
LeetCode 286 — https://leetcode.com/problems/walls-and-gates/

Grid mein:
  -1 = Wall (obstacle)
   0 = Gate
  INF = Empty room

Har empty room ko nearest gate ka distance se fill karo.
INF = 2147483647

Input:
  INF -1  0 INF
  INF INF INF -1
  INF -1 INF -1
   0 -1 INF INF

Output:
   3 -1  0  1
   2  2  1 -1
   1 -1  2 -1
   0 -1  3  4

Approach: Multi-Source BFS from all gates (0s)
Time: O(m*n), Space: O(m*n)
"""

from collections import deque

INF = 2147483647

def walls_and_gates(rooms) -> None:
    """In-place modify karo."""
    if not rooms: return
    rows, cols = len(rooms), len(rooms[0])
    queue = deque()

    # All gates (0s) as sources
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] == 0:
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols and rooms[nr][nc] == INF:
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))

print("--- Walls and Gates ---")
rooms = [
    [INF, -1,   0, INF],
    [INF, INF, INF, -1],
    [INF, -1,  INF, -1],
    [  0, -1,  INF, INF]
]
walls_and_gates(rooms)
for row in rooms:
    print([x if x != INF else 'INF' for x in row])
# 3 -1 0 1
# 2 2 1 -1
# 1 -1 2 -1
# 0 -1 3 4
