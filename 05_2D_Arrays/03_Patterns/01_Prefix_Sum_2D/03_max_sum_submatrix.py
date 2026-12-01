"""
Max Sum of Rectangle No Larger Than K

LeetCode 363: https://leetcode.com/problems/max-sum-of-rectangle-no-larger-than-k/
Difficulty: Hard

Problem:
Given a matrix and integer k, find the max sum of a rectangle
in the matrix such that its sum is no larger than k.

Input: matrix = [[1,0,1],[0,-2,3]], k = 2
Output: 2
Explanation: Rectangle [[0,1],[-2,3]] has sum = 2

Time: O(m^2 x n log n), Space: O(n)
"""

import bisect

def max_sum_submatrix(matrix, k):
    """
    Fix top and bottom rows, reduce to 1D problem.
    For each column range, find max subarray sum <= k using sorted set.

    Time: O(m^2 x n log n), Space: O(n)
    """
    rows, cols = len(matrix), len(matrix[0])
    result = float('-inf')

    for r1 in range(rows):
        col_sum = [0] * cols

        for r2 in range(r1, rows):
            # Accumulate column sums
            for c in range(cols):
                col_sum[c] += matrix[r2][c]

            # Find max subarray sum <= k in col_sum
            sorted_prefix = [0]
            curr_sum = 0
            for val in col_sum:
                curr_sum += val
                # Find smallest prefix >= curr_sum - k
                idx = bisect.bisect_left(sorted_prefix, curr_sum - k)
                if idx < len(sorted_prefix):
                    result = max(result, curr_sum - sorted_prefix[idx])
                bisect.insort(sorted_prefix, curr_sum)

    return result


matrix1 = [[1, 0, 1], [0, -2, 3]]
k1 = 2
print(f"Matrix: {matrix1}, k={k1}")
print(f"Max sum <= {k1}: {max_sum_submatrix(matrix1, k1)}")  # 2

matrix2 = [[2, 2, -1]]
k2 = 3
print(f"\nMatrix: {matrix2}, k={k2}")
print(f"Max sum <= {k2}: {max_sum_submatrix(matrix2, k2)}")  # 3

print("\n[+] Max sum submatrix complete!")
