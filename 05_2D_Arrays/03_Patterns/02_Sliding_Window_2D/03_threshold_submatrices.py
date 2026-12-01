"""
Number of Submatrices That Have Sum Greater Than or Equal to Threshold

LeetCode 1292: https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/
Difficulty: Medium

Problem:
Return the maximum side-length of a square submatrix with sum <= threshold.

Input: mat = [[1,1,3,2,4,3,2],[1,1,3,2,4,3,2],[1,1,3,2,4,3,2]], threshold = 4
Output: 2

Time: O(m x n log(min(m,n))), Space: O(m x n)
"""

def max_side_length(mat, threshold):
    """
    Binary search on side length + prefix sum for validation.
    Time: O(m x n log(min(m,n))), Space: O(m x n)
    """
    rows, cols = len(mat), len(mat[0])

    # Build prefix sum
    prefix = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            prefix[i][j] = (mat[i-1][j-1]
                          + prefix[i-1][j]
                          + prefix[i][j-1]
                          - prefix[i-1][j-1])

    def window_sum(r1, c1, r2, c2):
        return (prefix[r2+1][c2+1]
              - prefix[r1][c2+1]
              - prefix[r2+1][c1]
              + prefix[r1][c1])

    def can_fit(k):
        for i in range(k - 1, rows):
            for j in range(k - 1, cols):
                if window_sum(i - k + 1, j - k + 1, i, j) <= threshold:
                    return True
        return False

    # Binary search on side length
    left, right = 1, min(rows, cols)
    result = 0
    while left <= right:
        mid = (left + right) // 2
        if can_fit(mid):
            result = mid
            left = mid + 1
        else:
            right = mid - 1

    return result


mat1 = [[1,1,3,2,4,3,2],[1,1,3,2,4,3,2],[1,1,3,2,4,3,2]]
print(f"Max side length (threshold=4): {max_side_length(mat1, 4)}")  # 2

mat2 = [[2,2,2,2,2],[2,2,2,2,2],[2,2,2,2,2],[2,2,2,2,2],[2,2,2,2,2]]
print(f"Max side length (threshold=1): {max_side_length(mat2, 1)}")  # 0

print("\n[+] Threshold submatrices complete!")
