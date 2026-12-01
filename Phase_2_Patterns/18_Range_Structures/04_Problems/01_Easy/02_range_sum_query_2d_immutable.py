# ============================================================
# Range Sum Query 2D — Immutable  (LeetCode 304 - Medium/Easy)
# ============================================================
# Given a 2D matrix, handle sumRegion(r1,c1,r2,c2) queries.
# Matrix does NOT change.
#
# 2D Prefix Sum:
#   pre[i][j] = sum of matrix[0..i-1][0..j-1]
#   sumRegion(r1,c1,r2,c2) = pre[r2+1][c2+1] - pre[r1][c2+1]
#                           - pre[r2+1][c1]   + pre[r1][c1]
#   (inclusion-exclusion on four rectangles)
#
# matrix = [[3,0,1,4,2],
#           [5,6,3,2,1],
#           [1,2,0,1,5],
#           [4,1,0,1,7],
#           [1,0,3,0,5]]
#
# sumRegion(2,1,4,3):
#   pre[5][4] - pre[2][4] - pre[5][1] + pre[2][1]
#   = 58 - 24 - 8 + 11 ... let's trust formula → 8
#
# Time: O(mn) build, O(1) query   Space: O(mn)
# ============================================================

from typing import List


class NumMatrix:
    """
    >>> matrix = [[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]
    >>> nm = NumMatrix(matrix)
    >>> nm.sumRegion(2,1,4,3)
    8
    >>> nm.sumRegion(1,1,2,2)
    11
    >>> nm.sumRegion(1,2,2,4)
    12
    """
    def __init__(self, matrix: List[List[int]]):
        if not matrix or not matrix[0]:
            self.pre = []
            return
        m, n      = len(matrix), len(matrix[0])
        self.pre  = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                self.pre[i][j] = (matrix[i-1][j-1]
                                  + self.pre[i-1][j]
                                  + self.pre[i][j-1]
                                  - self.pre[i-1][j-1])

    def sumRegion(self, r1: int, c1: int, r2: int, c2: int) -> int:
        return (self.pre[r2+1][c2+1]
                - self.pre[r1][c2+1]
                - self.pre[r2+1][c1]
                + self.pre[r1][c1])


if __name__ == "__main__":
    matrix = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5],
    ]
    nm    = NumMatrix(matrix)
    cases = [(2,1,4,3,8),(1,1,2,2,11),(1,2,2,4,12),(0,0,4,4,58)]
    for r1,c1,r2,c2,exp in cases:
        v = nm.sumRegion(r1,c1,r2,c2)
        print(f"  sumRegion({r1},{c1},{r2},{c2}) = {v}  {'✓' if v==exp else '✗'}")
