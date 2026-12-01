"""
01 Matrix — Multi-Source BFS
LeetCode 542 — https://leetcode.com/problems/01-matrix/

Har cell ka nearest 0 se distance dhundo.

Input:
  [[0,0,0],
   [0,1,0],
   [1,1,1]]

Output:
  [[0,0,0],
   [0,1,0],
   [1,2,1]]

Key insight: Sabhi 0s se simultaneously BFS start karo.
Brute force: Har 1 se BFS → O(m*n*(m+n))
Optimal: All 0s → queue, single BFS → O(m*n)

Time: O(m*n), Space: O(m*n)
"""

from collections import deque

# ============================================
# BRUTE FORCE: BFS from each 1
# Time: O((m*n)^2), Space: O(m*n)
# ============================================

def update_matrix_brute(mat):
    """Har 1 cell se BFS karo nearest 0 tak."""
    rows, cols = len(mat), len(mat[0])
    dist = [[0]*cols for _ in range(rows)]

    def bfs_from(r, c):
        queue = deque([(r, c, 0)])
        visited = {(r, c)}
        while queue:
            x, y, d = queue.popleft()
            if mat[x][y] == 0:
                return d
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                nx, ny = x+dx, y+dy
                if 0<=nx<rows and 0<=ny<cols and (nx,ny) not in visited:
                    visited.add((nx,ny))
                    queue.append((nx,ny,d+1))
        return float('inf')

    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 1:
                dist[r][c] = bfs_from(r, c)
    return dist


# ============================================
# OPTIMAL: MULTI-SOURCE BFS
# Time: O(m*n), Space: O(m*n)
# ============================================

def update_matrix(mat):
    """
    Sabhi 0s ko queue mein daalo distance=0 ke saath.
    BFS spread karo — har neighbor ka distance = current+1.

    Kyun optimal?
      - Har cell sirf ek baar process hoti hai
      - O(m*n) total
    """
    rows, cols = len(mat), len(mat[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    queue = deque()

    # All 0-cells: source with distance 0
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))

    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols:
                if dist[nr][nc] > dist[r][c] + 1:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))

    return dist


# ============================================
# TRACE
# ============================================

print("--- Multi-Source BFS Trace ---")
mat = [[0,0,0],[0,1,0],[1,1,1]]
print("Input:")
for row in mat: print(" ", row)

rows, cols = len(mat), len(mat[0])
dist = [[float('inf')]*cols for _ in range(rows)]
queue = deque()

for r in range(rows):
    for c in range(cols):
        if mat[r][c] == 0:
            dist[r][c] = 0
            queue.append((r, c))

print(f"Initial queue (all 0s): {list(queue)}")

step = 0
while queue:
    r, c = queue.popleft()
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        if 0<=nr<rows and 0<=nc<cols and dist[nr][nc] > dist[r][c]+1:
            dist[nr][nc] = dist[r][c] + 1
            queue.append((nr, nc))
            print(f"  step {step}: ({r},{c})→({nr},{nc}) dist={dist[nr][nc]}")
            step += 1

print("Output:")
for row in dist: print(" ", row)


# ============================================
# TESTS
# ============================================

print("\n--- 01 Matrix ---")
print(update_matrix([[0,0,0],[0,1,0],[1,1,1]]))
# [[0,0,0],[0,1,0],[1,2,1]]

print(update_matrix([[0,0,0],[0,1,0],[0,0,0]]))
# [[0,0,0],[0,1,0],[0,0,0]]
