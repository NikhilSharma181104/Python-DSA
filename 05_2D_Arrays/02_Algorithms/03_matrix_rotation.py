"""
Rotate Image 90° Clockwise — In-Place
LeetCode 48 — https://leetcode.com/problems/rotate-image/

Input:
  [[1,2,3],
   [4,5,6],
   [7,8,9]]
Output:
  [[7,4,1],
   [8,5,2],
   [9,6,3]]

Algorithm: Transpose + Reverse each row
  Step 1: Transpose (swap [i][j] with [j][i])
  Step 2: Reverse each row

Time: O(n²), Space: O(1)
"""

def rotate_90_clockwise(matrix):
    """
    Transpose:
      [[1,2,3],    [[1,4,7],
       [4,5,6],  →  [2,5,8],
       [7,8,9]]     [3,6,9]]

    Reverse each row:
      [[1,4,7],    [[7,4,1],
       [2,5,8],  →  [8,5,2],
       [3,6,9]]     [9,6,3]]

    Time: O(n²), Space: O(1)
    """
    n = len(matrix)

    # Step 1: Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix

def rotate_90_counter(matrix):
    """
    Counter-clockwise = Transpose + Reverse each column (or reverse rows then transpose).
    """
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse each column
    for col in range(n):
        top, bottom = 0, n - 1
        while top < bottom:
            matrix[top][col], matrix[bottom][col] = matrix[bottom][col], matrix[top][col]
            top += 1; bottom -= 1
    return matrix

def print_matrix(m):
    for row in m: print(" ", row)

print("--- Rotate 90° Clockwise ---")
mat = [[1,2,3],[4,5,6],[7,8,9]]
print("Before:"); print_matrix(mat)
rotate_90_clockwise(mat)
print("After:"); print_matrix(mat)
# [[7,4,1],[8,5,2],[9,6,3]]

print("\n--- Rotate 4×4 ---")
mat2 = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
print("Before:"); print_matrix(mat2)
rotate_90_clockwise(mat2)
print("After:"); print_matrix(mat2)
