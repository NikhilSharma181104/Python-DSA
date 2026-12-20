class Solution:
    def sortedMatrix(self, mat):
        rows, cols = len(mat), len(mat[0])
        all_vals=[]
        for row in mat:
            for val in row:
                all_vals.append(val)
        
        flat = sorted(all_vals)
        
        res = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(flat[i*cols + j])
            res.append(row)
        
        return res

class Solution:
    def diagonalSort(self, mat: List[List[int]]) -> List[List[int]]:
        rows, cols = len(mat), len(mat[0])
        result = copy.deepcopy(mat)

        from collections import defaultdict
        diags = defaultdict(list)

        for i in range(rows):
            for j in range(cols):
                diags[i - j].append(result[i][j])

        for key in diags:
            diags[key].sort()

        indices = defaultdict(int)
        for i in range(rows):
            for j in range(cols):
                key = i - j
                result[i][j] = diags[key][indices[key]]
                indices[key] += 1

        return result