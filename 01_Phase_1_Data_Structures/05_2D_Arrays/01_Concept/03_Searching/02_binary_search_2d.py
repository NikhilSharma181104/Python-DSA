"""
Binary Search in 2D Matrix
Sorted matrix pe efficient search

LeetCode 74: https://leetcode.com/problems/search-a-2d-matrix/
LeetCode 240: https://leetcode.com/problems/search-a-2d-matrix-ii/
"""

# ============================================
# TYPE 1: Fully sorted matrix (row-end < next-row-start)
# Binary search treating as 1D array
# Time: O(log(m x n)), Space: O(1)
# ============================================

def search_matrix_type1(matrix, target):
    """
    Matrix where last element of row < first element of next row
    Treat as flattened sorted array

    LeetCode 74 - Search a 2D Matrix
    Time: O(log(m x n)), Space: O(1)
    """
    if not matrix:
        return False

    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = (left + right) // 2
        mid_val = matrix[mid // cols][mid % cols]  # Convert 1D index to 2D

        if mid_val == target:
            return True
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1

    return False

matrix1 = [
    [1,  3,  5,  7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

print("--- Type 1: Fully Sorted Matrix ---")
for row in matrix1:
    print(row)
print(f"\nSearch 3: {search_matrix_type1(matrix1, 3)}")
print(f"Search 13: {search_matrix_type1(matrix1, 13)}")

# ============================================
# TYPE 2: Row + column sorted (staircase search)
# Time: O(m + n), Space: O(1)
# ============================================

def search_matrix_type2(matrix, target):
    """
    Each row sorted left to right
    Each column sorted top to bottom
    Start from top-right corner

    LeetCode 240 - Search a 2D Matrix II
    Time: O(m + n), Space: O(1)
    """
    if not matrix:
        return False

    rows, cols = len(matrix), len(matrix[0])
    row, col = 0, cols - 1  # Start top-right

    while row < rows and col >= 0:
        if matrix[row][col] == target:
            return True, (row, col)
        elif matrix[row][col] > target:
            col -= 1  # Too big, go left
        else:
            row += 1  # Too small, go down

    return False, (-1, -1)

matrix2 = [
    [1,  4,  7,  11],
    [2,  5,  8,  12],
    [3,  6,  9,  16],
    [10, 13, 14, 17]
]

print("\n--- Type 2: Row + Column Sorted (Staircase) ---")
for row in matrix2:
    print(row)
print(f"\nSearch 5: {search_matrix_type2(matrix2, 5)}")
print(f"Search 20: {search_matrix_type2(matrix2, 20)}")

# ============================================
# BINARY SEARCH ON EACH ROW
# ============================================

def search_each_row(matrix, target):
    """
    Binary search on each sorted row
    Time: O(m log n), Space: O(1)
    """
    def binary_search(row, target):
        left, right = 0, len(row) - 1
        while left <= right:
            mid = (left + right) // 2
            if row[mid] == target:
                return mid
            elif row[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    for i, row in enumerate(matrix):
        col = binary_search(row, target)
        if col != -1:
            return (i, col)
    return (-1, -1)

print("\n--- Binary Search Each Row ---")
print(f"Search 9: {search_each_row(matrix2, 9)}")

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Fully sorted matrix: O(log(m x n)) - treat as 1D
[+] Row+col sorted: O(m + n) - staircase from top-right
[+] Each row sorted: O(m log n) - binary search per row
[+] Unsorted: O(m x n) - linear search

WHICH TO USE?
- Fully sorted (row-end < next-row-start) -> Type 1
- Row and column both sorted -> Type 2 (staircase)
- Only rows sorted -> Binary search each row
"""

