"""
Maximum Average Submatrix of Size k x k

Problem:
Given a matrix, find the k x k submatrix with the maximum average.

Input: matrix = [[1,2,3,4],[5,6,7,8],[9,1,2,3],[4,5,6,7]], k = 2
Output: 6.5  (submatrix [[5,6],[9,1]] -> no, [[6,7],[1,2]] -> no, [[5,6],[9,1]] -> 21/4=5.25)

Time: O(m x n), Space: O(m x n)
"""

def max_average_submatrix(matrix, k):
    """
    Build 2D prefix sum, slide k x k window, track max average.
    Time: O(m x n), Space: O(m x n)
    """
    rows, cols = len(matrix), len(matrix[0])

    # Build prefix sum
    prefix = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            prefix[i][j] = (matrix[i-1][j-1]
                          + prefix[i-1][j]
                          + prefix[i][j-1]
                          - prefix[i-1][j-1])

    max_sum = float('-inf')
    best_pos = (0, 0)

    for i in range(k, rows + 1):
        for j in range(k, cols + 1):
            curr = (prefix[i][j]
                  - prefix[i-k][j]
                  - prefix[i][j-k]
                  + prefix[i-k][j-k])
            if curr > max_sum:
                max_sum = curr
                best_pos = (i - k, j - k)  # top-left corner

    return round(max_sum / (k * k), 5), best_pos


matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 1, 2, 3],
    [4, 5, 6, 7]
]

print("Matrix:")
for row in matrix:
    print(row)

avg, pos = max_average_submatrix(matrix, 2)
print(f"\nMax average 2x2 submatrix: {avg} at top-left {pos}")

avg3, pos3 = max_average_submatrix(matrix, 3)
print(f"Max average 3x3 submatrix: {avg3} at top-left {pos3}")

print("\n[+] Max average submatrix complete!")
