# ============================================================
# 0-1 BFS
# ============================================================
# Shortest path when edge weights are only 0 or 1.
# Uses a DEQUE instead of a min-heap.
#   Weight 0 → appendleft (free, explore immediately)
#   Weight 1 → append     (costs 1, explore later)
# Effectively acts as a priority queue but in O(V+E) instead
# of O(E log V) — no need for a heap.
#
# Why it works:
#   Deque always has elements in non-decreasing distance order.
#   Cost-0 edges don't increase distance → front of deque.
#   Cost-1 edges increase distance by 1 → back of deque.
# ============================================================

from collections import deque
from typing import List
import math


# ----------------------------------------------------------
# Problem 1: Minimum Cost to Reach Destination (custom)
# ----------------------------------------------------------
# Grid where moving right/down costs 0 if arrow points that
# way, else 1 (need to change the arrow, cost=1).
# LeetCode 1368: Minimum Cost to Make at Least One Valid Path
# ----------------------------------------------------------
def min_cost(grid: List[List[int]]) -> int:
    """
    Grid values: 1=right, 2=left, 3=down, 4=up
    Cost 0 if moving in arrow direction, else 1.
    Find min cost to reach bottom-right from top-left.
    """
    rows, cols = len(grid), len(grid[0])
    # Directions: right=1, left=2, down=3, up=4
    dirs = {1:(0,1), 2:(0,-1), 3:(1,0), 4:(-1,0)}

    dist = [[math.inf] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq = deque([(0, 0, 0)])   # (cost, row, col)

    while dq:
        cost, r, c = dq.popleft()

        if cost > dist[r][c]:
            continue

        for direction, (dr, dc) in dirs.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                # Cost 0 if grid arrow matches direction, else 1
                edge_cost = 0 if grid[r][c] == direction else 1
                new_cost  = cost + edge_cost
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    if edge_cost == 0:
                        dq.appendleft((new_cost, nr, nc))   # free — front
                    else:
                        dq.append((new_cost, nr, nc))       # cost 1 — back

    return dist[rows-1][cols-1]


# ----------------------------------------------------------
# Problem 2: Shortest Path in Binary Matrix  (LC 1091 - Medium)
# ----------------------------------------------------------
# 8-directional movement, only through 0s.
# All edges weight 1 → plain BFS (shown for comparison).
# ----------------------------------------------------------
def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    n = len(grid)
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        return -1

    queue = deque([(0, 0, 1)])   # (row, col, path_length)
    grid[0][0] = 1               # mark visited

    while queue:
        r, c, length = queue.popleft()
        if r == n-1 and c == n-1:
            return length
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    queue.append((nr, nc, length + 1))
    return -1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    grid = [[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]]
    print("Min cost (0-1 BFS):", min_cost(grid))   # 3

    binary = [[0,0,0],[1,1,0],[1,1,0]]
    print("Shortest path:", shortest_path_binary_matrix(binary))   # 4
