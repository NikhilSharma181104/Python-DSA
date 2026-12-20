class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        row, col = len(mat), len(mat[0])
        diagonals = {}

        for i in range(row):
            for j in range(col):
                key = i + j
                if key not in diagonals:
                    diagonals[key]= []
                diagonals[key].append(mat[i][j])

        res = []
        for key in sorted(diagonals):
            if key % 2 == 0:
                for val in reversed(diagonals[key]):
                    res.append(val)
            else:
                for val in diagonals[key]:
                    res.append(val)

        return res

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix:
            return []

        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1

            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result

class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix = []
        for i in range(n):
            matrix.append([0] * n)
        top, bottom, left, right = 0, n - 1, 0, n - 1
        num = 1

        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                matrix[top][j] = num
                num += 1
            top += 1

            for i in range(top, bottom + 1):
                matrix[i][right] = num
                num += 1
            right -= 1

            if top <= bottom:
                for j in range(right, left - 1, -1):
                    matrix[bottom][j] = num
                    num += 1
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    matrix[i][left] = num
                    num += 1
                left += 1

        return matrix

class Solution:
    def boundaryTraversal(self, mat: list[list[int]]) -> list[int]:
        if not matrix:
            return []
    
        rows, cols = len(matrix), len(matrix[0])
        result = []
    
        if rows == 1:
            return matrix[0]
        if cols == 1:
            col_result = []
            for i in range(rows):
                col_result.append(matrix[i][0])
            return col_result
    
        for j in range(cols):
            result.append(matrix[0][j])
        for i in range(1, rows):
            result.append(matrix[i][cols - 1])
        for j in range(cols - 2, -1, -1):
            result.append(matrix[rows - 1][j])
        for i in range(rows - 2, 0, -1):
            result.append(matrix[i][0])
    
        return result