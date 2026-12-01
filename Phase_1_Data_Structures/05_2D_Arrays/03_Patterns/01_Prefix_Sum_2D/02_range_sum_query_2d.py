"""
Range Sum Query 2D - Immutable

LeetCode 304: https://leetcode.com/problems/range-sum-query-2d-immutable/
Difficulty: Medium

Problem:
Given a 2D matrix, handle multiple queries of the form:
sumRegion(row1, col1, row2, col2) - return sum of rectangle

Input:
matrix = [[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]
sumRegion(2,1,4,3) -> 8
sumRegion(1,1,2,2) -> 11
sumRegion(1,2,2,4) -> 12

Time: O(m x n) build, O(1) per query
Space: O(m x n)
"""

class NumMatrix:
    def __init__(self, matrix):
        """
        Build 2D prefix sum on initialization
        Time: O(m x n), Space: O(m x n)
        """
        rows, cols = len(matrix), len(matrix[0])
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                self.prefix[i][j] = (matrix[i-1][j-1]
                                   + self.prefix[i-1][j]
                                   + self.prefix[i][j-1]
                                   - self.prefix[i-1][j-1])

    def sumRegion(self, row1, col1, row2, col2):
        """
        Return sum of rectangle (row1,col1) to (row2,col2)
        Time: O(1)
        """
        return (self.prefix[row2+1][col2+1]
              - self.prefix[row1][col2+1]
              - self.prefix[row2+1][col1]
              + self.prefix[row1][col1])


matrix = [
    [3, 0, 1, 4, 2],
    [5, 6, 3, 2, 1],
    [1, 2, 0, 1, 5],
    [4, 1, 0, 1, 7],
    [1, 0, 3, 0, 5]
]

nm = NumMatrix(matrix)
print(f"sumRegion(2,1,4,3) = {nm.sumRegion(2,1,4,3)}")  # 8
print(f"sumRegion(1,1,2,2) = {nm.sumRegion(1,1,2,2)}")  # 11
print(f"sumRegion(1,2,2,4) = {nm.sumRegion(1,2,2,4)}")  # 12

print("\n[+] Range sum query 2D complete!")
