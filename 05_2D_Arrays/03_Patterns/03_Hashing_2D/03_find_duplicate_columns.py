"""
Find Duplicate Columns in Matrix

Problem:
Given a 2D matrix, find all columns that appear more than once.

Input:
matrix = [[1,2,1,3],[4,5,4,6],[7,8,7,9]]
Output: [(0, 2)]  -> column 0 and column 2 are identical

Time: O(m x n), Space: O(m x n)
"""

def find_duplicate_columns(matrix):
    """
    Extract each column as tuple, track with dict.
    Time: O(m x n), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])
    seen = {}
    duplicates = []

    for j in range(cols):
        col = tuple(matrix[i][j] for i in range(rows))
        if col in seen:
            duplicates.append((seen[col], j))
        else:
            seen[col] = j

    return duplicates


matrix = [
    [1, 2, 1, 3],
    [4, 5, 4, 6],
    [7, 8, 7, 9]
]

print("Matrix:")
for row in matrix:
    print(f"  {row}")

print(f"\nDuplicate column pairs: {find_duplicate_columns(matrix)}")

# No duplicates case
matrix2 = [[1, 2, 3], [4, 5, 6]]
print(f"\nNo duplicates: {find_duplicate_columns(matrix2)}")

print("\n[+] Duplicate columns complete!")
