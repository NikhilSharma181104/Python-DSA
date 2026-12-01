"""
Sort Entire Matrix and Sort Diagonals
Flatten-sort-reshape and diagonal sorting

LeetCode 1329: https://leetcode.com/problems/sort-the-matrix-diagonally/
"""

import copy

matrix = [
    [5, 3, 8, 1],
    [2, 7, 4, 9],
    [6, 1, 3, 5]
]

def print_matrix(m, label=""):
    if label:
        print(f"\n{label}:")
    for row in m:
        print(row)

print_matrix(matrix, "Original")

# ============================================
# SORT WHOLE MATRIX (Flatten -> Sort -> Reshape)
# ============================================

def sort_whole_matrix(matrix):
    """
    Sort all elements treating matrix as one flat array
    Time: O(m x n log(m x n)), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])

    # Step 1: Flatten the matrix into a 1D list
    # List comprehension: flat = sorted(val for row in matrix for val in row)
    all_vals = []
    for row in matrix:
        for val in row:
            all_vals.append(val)
    flat = sorted(all_vals)

    # Step 2: Reshape back into matrix
    # List comprehension: return [[flat[i * cols + j] for j in range(cols)] for i in range(rows)]
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(flat[i * cols + j])
        result.append(row)
    return result

print_matrix(sort_whole_matrix(matrix), "Whole Matrix Sorted")

# ============================================
# SORT DIAGONALS
# ============================================

def sort_matrix_diagonally(matrix):
    """
    Sort each diagonal (top-left to bottom-right) independently

    LeetCode 1329 - Sort the Matrix Diagonally
    Time: O(m x n log(min(m,n))), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])
    result = copy.deepcopy(matrix)

    # Group elements by diagonal key (i - j)
    from collections import defaultdict
    diags = defaultdict(list)

    for i in range(rows):
        for j in range(cols):
            diags[i - j].append(result[i][j])

    # Sort each diagonal
    for key in diags:
        diags[key].sort()

    # Put back sorted values
    indices = defaultdict(int)
    for i in range(rows):
        for j in range(cols):
            key = i - j
            result[i][j] = diags[key][indices[key]]
            indices[key] += 1

    return result

print_matrix(sort_matrix_diagonally(matrix), "Diagonals Sorted")

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Sort whole matrix: flatten -> sort -> reshape
[+] Sort diagonals: group by (i-j), sort each group
[+] Sort rows by column: sorted(matrix, key=lambda r: r[col])
[+] Individual sort algorithms (bubble, merge) don't apply to 2D
[+] LeetCode 1329 - Sort the Matrix Diagonally
"""