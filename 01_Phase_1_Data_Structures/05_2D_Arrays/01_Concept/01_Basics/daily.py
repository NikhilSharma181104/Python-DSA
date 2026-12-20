class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        rows = len(matrix)
        cols = len(matrix[0])

        res = []

        for i in range(cols):
            temp = []
            for j in range(rows):
                temp.append(matrix[j][i])
            res.append(temp)
        
        return res

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()

class Solution:
    def rotateMatrix(self, mat: list[list[int]]) -> None:
        n = len(mat)

        for i in range(n):
            for j in range(i+1, n):
                mat[i][j], mat[j][i] = mat[j][i], mat[i][j]

        mat.reverse()

class Solution:
	def rotateMatrix(self, mat):
		for row in mat:
		    row.reverse()
		   
		mat.reverse()