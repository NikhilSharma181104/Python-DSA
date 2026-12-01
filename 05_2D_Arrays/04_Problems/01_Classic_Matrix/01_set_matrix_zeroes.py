"""
Set Matrix Zeroes
If element is 0, set its entire row and column to 0

LeetCode 73: https://leetcode.com/problems/set-matrix-zeroes/
Difficulty: Medium
Companies: Amazon, Microsoft, Facebook
Time: O(m x n), Space: O(1)
"""

import copy

matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

def set_zeroes(matrix):
    """
    In-place: use first row and column as markers
    Time: O(m x n), Space: O(1)
    """
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][j] == 0 for j in range(cols))
    first_col_zero = any(matrix[i][0] == 0 for i in range(rows))

    # Use first row/col as markers
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    # Zero out cells based on markers
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    # Handle first row and column
    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0
    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0

    return matrix

print("Before:")
for row in matrix:
    print(row)

set_zeroes(matrix)
print("\nAfter:")
for row in matrix:
    print(row)

# Test 2
matrix2 = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
print("\nBefore:")
for row in matrix2:
    print(row)
set_zeroes(matrix2)
print("After:")
for row in matrix2:
    print(row)

print("\n[+] Set matrix zeroes complete!")
