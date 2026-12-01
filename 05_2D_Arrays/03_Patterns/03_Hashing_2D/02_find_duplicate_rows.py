"""
Find Duplicate Rows in Matrix

Problem:
Given a 2D matrix, find all rows that appear more than once.
Return pairs of indices (first_occurrence, duplicate).

Input:
matrix = [[1,2,3],[4,5,6],[1,2,3],[7,8,9],[4,5,6]]
Output: [(0,2), (1,4)]

Time: O(m x n), Space: O(m x n)
"""

def find_duplicate_rows(matrix):
    """
    Convert each row to tuple (hashable), track with dict.
    Time: O(m x n), Space: O(m x n)
    """
    seen = {}       # {row_tuple: first_index}
    duplicates = [] # [(first_index, duplicate_index)]

    for i, row in enumerate(matrix):
        key = tuple(row)
        if key in seen:
            duplicates.append((seen[key], i))
        else:
            seen[key] = i

    return duplicates


def unique_rows(matrix):
    """
    Return only unique rows, maintaining order.
    Time: O(m x n), Space: O(m x n)
    """
    seen = set()
    result = []
    for row in matrix:
        key = tuple(row)
        if key not in seen:
            seen.add(key)
            result.append(list(row))
    return result


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [1, 2, 3],
    [7, 8, 9],
    [4, 5, 6]
]

print("Matrix:")
for i, row in enumerate(matrix):
    print(f"  Row {i}: {row}")

print(f"\nDuplicate row pairs: {find_duplicate_rows(matrix)}")

print("\nUnique rows:")
for row in unique_rows(matrix):
    print(f"  {row}")

print("\n[+] Duplicate rows complete!")
