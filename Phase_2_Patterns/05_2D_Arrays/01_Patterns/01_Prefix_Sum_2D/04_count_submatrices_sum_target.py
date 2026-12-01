"""
Number of Submatrices That Sum to Target

LeetCode 1074: https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/
Difficulty: Hard

Problem:
Given a matrix and a target, return the number of non-empty submatrices
that sum to target.

Input: matrix = [[0,1,0],[1,1,1],[0,1,0]], target = 0
Output: 4

Time: O(m^2 x n), Space: O(n)
"""

def num_submatrix_sum_target(matrix, target):
    """
    Fix top and bottom rows, reduce to 1D subarray sum = target.
    Use prefix sum + hashmap (same as LC 560).

    Time: O(m^2 x n), Space: O(n)
    """
    rows, cols = len(matrix), len(matrix[0])
    count = 0

    for r1 in range(rows):
        col_sum = [0] * cols

        for r2 in range(r1, rows):
            for c in range(cols):
                col_sum[c] += matrix[r2][c]

            # Count subarrays in col_sum with sum = target
            prefix_count = {0: 1}
            curr = 0
            for val in col_sum:
                curr += val
                count += prefix_count.get(curr - target, 0)
                prefix_count[curr] = prefix_count.get(curr, 0) + 1

    return count


matrix1 = [[0,1,0],[1,1,1],[0,1,0]]
print(f"Matrix:")
for row in matrix1:
    print(row)
print(f"Submatrices with sum = 0: {num_submatrix_sum_target(matrix1, 0)}")  # 4

matrix2 = [[1,-1],[-1,1]]
print(f"\nSubmatrices with sum = 0: {num_submatrix_sum_target(matrix2, 0)}")  # 5

matrix3 = [[904]]
print(f"\nSubmatrices with sum = 0: {num_submatrix_sum_target(matrix3, 0)}")  # 0

print("\n[+] Count submatrices sum target complete!")
