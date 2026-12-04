"""
Search a 2D Matrix

LeetCode 74: https://leetcode.com/problems/search-a-2d-matrix/
Difficulty: Medium
Companies: Amazon, Microsoft, Apple

Problem:
Matrix where each row is sorted and last element of row < first of next row.
Search for target efficiently.

Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: True

Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: False

Time: O(log(m x n)), Space: O(1)
"""

def search_matrix(matrix, target):
    """
    Treat as flattened sorted 1D array.
    Convert 1D mid index -> 2D: row = mid // cols, col = mid % cols

    Time: O(log(m x n)), Space: O(1)
    """
    if not matrix:
        return False

    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = (left + right) // 2
        mid_val = matrix[mid // cols][mid % cols]

        if mid_val == target:
            return True
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1

    return False


matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
print("Matrix:")
for row in matrix:
    print(f"  {row}")

print(f"\nSearch 3:  {search_matrix(matrix, 3)}")   # True
print(f"Search 13: {search_matrix(matrix, 13)}")  # False
print(f"Search 60: {search_matrix(matrix, 60)}")  # True
print(f"Search 1:  {search_matrix(matrix, 1)}")   # True

print("\n[+] Search 2D matrix (LC 74) complete!")
