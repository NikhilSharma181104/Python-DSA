"""
Number of Islands - Count connected components of '1's

LeetCode 200: https://leetcode.com/problems/number-of-islands/
Difficulty: Medium
Companies: Amazon, Google, Facebook, Microsoft, Bloomberg
Time: O(m x n), Space: O(m x n)
"""

def num_islands(grid):
    """
    DFS: sink each island (mark visited as '0')
    Time: O(m x n), Space: O(m x n) recursion stack
    """
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(i, j):
        if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != '1':
            return
        grid[i][j] = '0'  # Sink (mark visited)
        dfs(i+1, j)
        dfs(i-1, j)
        dfs(i, j+1)
        dfs(i, j-1)

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '1':
                dfs(i, j)
                count += 1

    return count

grid1 = [
    ['1','1','1','1','0'],
    ['1','1','0','1','0'],
    ['1','1','0','0','0'],
    ['0','0','0','0','0']
]
print("Grid 1:")
for row in grid1:
    print(row)
print(f"Islands: {num_islands([row[:] for row in grid1])}")

grid2 = [
    ['1','1','0','0','0'],
    ['1','1','0','0','0'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1']
]
print("\nGrid 2:")
for row in grid2:
    print(row)
print(f"Islands: {num_islands([row[:] for row in grid2])}")

print("\n[+] Number of islands complete!")
