"""
Search a 2D Matrix II

LeetCode 240: https://leetcode.com/problems/search-a-2d-matrix-ii/
Difficulty: Medium
Companies: Amazon, Google, Microsoft, Apple

Problem:
Matrix where each row and each column is sorted in ascending order.
Search for target.

Input: matrix = [[1,4,7,11],[2,5,8,12],[3,6,9,16],[10,13,14,17]], target = 5
Output: True

Input: same matrix, target = 20
Output: False

Time: O(m + n), Space: O(1)
"""

def search_matrix(matrix, target):
    """
    Staircase search: start from top-right corner.
    - target < current -> move left (eliminate column)
    - target > current -> move down (eliminate row)

    Time: O(m + n), Space: O(1)
    """
    if not matrix:
        return False

    rows, cols = len(matrix), len(matrix[0])
    row, col = 0, cols - 1  # Top-right corner

    while row < rows and col >= 0:
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] > target:
            col -= 1  # Too big, go left
        else:
            row += 1  # Too small, go down

    return False


matrix = [
    [1,  4,  7,  11, 15],
    [2,  5,  8,  12, 19],
    [3,  6,  9,  16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
]

print("Matrix:")
for row in matrix:
    print(f"  {row}")

print(f"\nSearch 5:  {search_matrix(matrix, 5)}")   # True
print(f"Search 20: {search_matrix(matrix, 20)}")  # False
print(f"Search 1:  {search_matrix(matrix, 1)}")   # True
print(f"Search 30: {search_matrix(matrix, 30)}")  # True

print("\n[+] Search 2D matrix II (LC 240) complete!")
