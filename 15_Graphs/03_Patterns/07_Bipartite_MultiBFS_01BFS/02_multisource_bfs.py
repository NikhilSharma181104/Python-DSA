# ============================================================
# Multi-source BFS Problems
# ============================================================
# Seed BFS with ALL source nodes simultaneously.
# Result: shortest distance from nearest source to each cell.
# ============================================================

from collections import deque
from typing import List


# ----------------------------------------------------------
# Problem 1: 01 Matrix  (LeetCode 542 - Medium)
# ----------------------------------------------------------
# Grid of 0s and 1s. For each cell, find distance to nearest 0.
# Multi-source BFS from all 0s simultaneously.
# Each 1 gets the distance of the first BFS wave that reaches it.
#
# Time: O(m*n)  Space: O(m*n)
# ----------------------------------------------------------
def update_matrix(mat: List[List[int]]) -> List[List[int]]:
    rows, cols = len(mat), len(mat[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    queue = deque()

    # Seed all 0s as sources at distance 0
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if dist[r][c] + 1 < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))

    return dist


# ----------------------------------------------------------
# Problem 2: Walls and Gates  (LeetCode 286 - Medium)
# ----------------------------------------------------------
# Grid: INF=empty, -1=wall, 0=gate.
# Fill each empty room with distance to nearest gate.
# Multi-source BFS from all gates.
#
# Time: O(m*n)  Space: O(m*n)
# ----------------------------------------------------------
INF = 2147483647

def walls_and_gates(rooms: List[List[int]]) -> None:
    rows, cols = len(rooms), len(rooms[0])
    queue = deque()

    # Seed all gates (value 0)
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] == 0:
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == INF:
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    mat = [[0,0,0],[0,1,0],[1,1,1]]
    print("01 Matrix:")
    for row in update_matrix(mat):
        print(" ", row)
    # [[0,0,0],[0,1,0],[1,2,1]]

    rooms = [[INF,-1,0,INF],[INF,INF,INF,-1],[INF,-1,INF,-1],[0,-1,INF,INF]]
    walls_and_gates(rooms)
    print("\nWalls and Gates:")
    for row in rooms:
        print(" ", row)
