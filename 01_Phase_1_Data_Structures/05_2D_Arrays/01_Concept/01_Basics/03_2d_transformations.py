"""
2D Array Transformations
Transpose, rotate, flip - interview mein bahut common!

Time: O(m x n) for most transformations
"""

def print_matrix(matrix, label=""):
    if label:
        print(f"\n{label}:")
    for row in matrix:
        print(row)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print_matrix(matrix, "Original")

# ============================================
# TRANSPOSE
# ============================================

def transpose(matrix):
    """
    Rows become columns, columns become rows
    matrix[i][j] -> result[j][i]

    Time: O(m x n), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])
    # List comprehension: return [[matrix[j][i] for j in range(rows)] for i in range(cols)]
    result = []
    for i in range(cols):
        row = []
        for j in range(rows):
            row.append(matrix[j][i])
        result.append(row)
    return result

def transpose_inplace_square(matrix):
    """
    In-place transpose (only for square matrix)
    Time: O(n^2), Space: O(1)
    """
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    return matrix

def transpose_inplace_square(matrix):
    """
    In-place transpose (only for square matrix)
    Time: O(n^2), Space: O(1)
    """
    m, n = len(matrix), len(matrix[0])
    result = [[0] * m for _ in range(n)]

    for i in range(m):
        for j in range(n):
            result[j][i] = matrix[i][j]
    return result

print_matrix(transpose(matrix), "Transpose")
# print_matrix(transpose_inplace(matrix), "Transpose In-place")

# ============================================
# ROTATE
# ============================================

def rotate_90_clockwise(matrix):
    """
    90 degrees clockwise
    Step 1: Transpose
    Step 2: Reverse each row

    Time: O(n^2), Space: O(1) in-place
    """
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse each row
    for row in matrix:
        row.reverse()
    return matrix

def rotate_90_counter_clockwise(matrix):
    """
    90 degrees counter-clockwise
    Step 1: Transpose
    Step 2: Reverse each column (reverse row order)

    Time: O(n^2), Space: O(1) in-place
    """
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse row order
    matrix.reverse()
    return matrix

def rotate_180(matrix):
    """
    180 degrees = reverse all rows + reverse each row
    Time: O(n^2), Space: O(1)
    """
    matrix.reverse()
    for row in matrix:
        row.reverse()
    return matrix

import copy

m1 = copy.deepcopy(matrix)
print_matrix(rotate_90_clockwise(m1), "Rotate 90 Clockwise")

m2 = copy.deepcopy(matrix)
print_matrix(rotate_90_counter_clockwise(m2), "Rotate 90 Counter-Clockwise")

m3 = copy.deepcopy(matrix)
print_matrix(rotate_180(m3), "Rotate 180")

# ============================================
# FLIP
# ============================================

def flip_horizontal(matrix):
    """
    Mirror left-right (reverse each row)
    Time: O(m x n), Space: O(n) - creates new matrix
    """
    # List comprehension: return [row[::-1] for row in matrix]
    result = []
    for row in matrix:
        result.append(row[::-1])
    return result

def flip_horizontal_inplace(matrix):
    """
    Mirror left-right in-place (reverse each row)
    Time: O(m x n), Space: O(1)
    """
    for row in matrix:
        row.reverse()

def flip_vertical(matrix):
    """
    Mirror top-bottom (reverse row order)
    Time: O(m), Space: O(m) - creates new matrix
    """
    return matrix[::-1]

def flip_vertical_inplace(matrix):
    """
    Mirror top-bottom in-place (reverse row order)
    Time: O(m), Space: O(1)
    """
    matrix.reverse()

print_matrix(flip_horizontal(matrix), "Flip Horizontal")
print_matrix(flip_vertical(matrix), "Flip Vertical")

m4 = copy.deepcopy(matrix)
flip_horizontal_inplace(m4)
print_matrix(m4, "Flip Horizontal In-place")

m5 = copy.deepcopy(matrix)
flip_vertical_inplace(m5)
print_matrix(m5, "Flip Vertical In-place")

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Transpose: matrix[i][j] -> result[j][i]
[+] Rotate 90 CW: Transpose + reverse each row
[+] Rotate 90 CCW: Transpose + reverse row order
[+] Rotate 180: Reverse all + reverse each row
[+] Flip H: Reverse each row
[+] Flip V: Reverse row order
[+] In-place rotation only works for square matrices
[+] LeetCode 48 - Rotate Image (very common interview Q)
"""

