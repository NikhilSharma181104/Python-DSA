"""
Linear Search in 2D Array
Brute force - har element check karo

Time: O(m x n), Space: O(1)
"""

matrix = [
    [5,  3,  8,  1],
    [12, 7,  2,  9],
    [4,  15, 6,  11],
    [10, 13, 14, 16]
]

# ============================================
# BASIC LINEAR SEARCH
# ============================================

def linear_search_2d(matrix, target):
    """
    Search target in unsorted 2D matrix
    Time: O(m x n), Space: O(1)
    """
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == target:
                return (i, j)
    return (-1, -1)

print("Matrix:")
for row in matrix:
    print(row)

target = 15
result = linear_search_2d(matrix, target)
print(f"\nSearch {target}: found at {result}")

target = 99
result = linear_search_2d(matrix, target)
print(f"Search {target}: found at {result}")

# ============================================
# SEARCH ALL OCCURRENCES
# ============================================

def find_all_occurrences(matrix, target):
    """
    Find all positions where target appears
    Time: O(m x n), Space: O(k) where k = occurrences
    """
    positions = []
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == target:
                positions.append((i, j))
    return positions

matrix_dup = [
    [1, 2, 3],
    [4, 2, 6],
    [7, 8, 2]
]
print("\n--- Find All Occurrences ---")
print(f"All positions of 2: {find_all_occurrences(matrix_dup, 2)}")

# ============================================
# SEARCH IN EACH ROW (Row-wise linear)
# ============================================

def search_row_by_row(matrix, target):
    """
    Search row by row - useful when rows are sorted
    Time: O(m x n) worst, O(m) best (found in first row)
    """
    for i, row in enumerate(matrix):
        if target in row:
            return (i, row.index(target))
    return (-1, -1)

print("\n--- Row-by-Row Search ---")
print(f"Search 6: {search_row_by_row(matrix, 6)}")