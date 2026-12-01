"""
Sorting Rows and Columns in 2D Matrix
Individual sort algorithms don't apply to 2D -
instead we sort rows, columns, or by a key

Time: O(m x n log n) for sorting all rows
"""

matrix = [
    [3, 1, 4, 2],
    [8, 5, 7, 6],
    [2, 9, 1, 5],
    [6, 3, 8, 4]
]

def print_matrix(m, label=""):
    if label:
        print(f"\n{label}:")
    for row in m:
        print(row)

import copy

print_matrix(matrix, "Original")

# ============================================
# SORT EACH ROW
# ============================================

def sort_each_row(matrix):
    """
    Sort every row independently
    Time: O(m x n log n), Space: O(1)
    """
    return [sorted(row) for row in matrix]

def sort_each_row_desc(matrix):
    """Sort each row in descending order"""
    return [sorted(row, reverse=True) for row in matrix]

print_matrix(sort_each_row(matrix), "Each Row Sorted (Asc)")
print_matrix(sort_each_row_desc(matrix), "Each Row Sorted (Desc)")

# ============================================
# SORT EACH COLUMN
# ============================================

def sort_each_column(matrix):
    """
    Sort every column independently
    Time: O(m x n log m), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])
    result = copy.deepcopy(matrix)

    for j in range(cols):
        col = sorted(result[i][j] for i in range(rows))
        for i in range(rows):
            result[i][j] = col[i]

    return result

print_matrix(sort_each_column(matrix), "Each Column Sorted")

# ============================================
# SORT ROWS BY A SPECIFIC COLUMN
# ============================================

def sort_by_column(matrix, col_index, reverse=False):
    """
    Sort rows based on values in a specific column
    Like sorting a table by a column

    Time: O(m log m), Space: O(m x n)
    """
    return sorted(matrix, key=lambda row: row[col_index], reverse=reverse)

data = [
    ["Alice", 85, 22],
    ["Bob",   92, 20],
    ["Carol", 78, 21],
    ["Dave",  92, 19]
]

print("\n--- Sort by Column ---")
print("Original:")
for row in data:
    print(row)

print("\nSorted by marks (col 1):")
for row in sort_by_column(data, 1):
    print(row)

print("\nSorted by marks desc, then age asc:")
sorted_data = sorted(data, key=lambda row: (-row[1], row[2]))
for row in sorted_data:
    print(row)