"""
Kth Smallest Element in a Sorted Matrix

LeetCode 378: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/
Difficulty: Medium
Companies: Google, Amazon, Facebook

Problem:
Given n x n matrix where each row and column is sorted,
find the kth smallest element.

Input: matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8
Output: 13

Input: matrix = [[-5]], k = 1
Output: -5

Time: O(n log(max-min)), Space: O(1)
"""

def kth_smallest(matrix, k):
    """
    Binary search on value range [min, max].
    Count elements <= mid using staircase from bottom-left.

    Time: O(n log(max-min)), Space: O(1)
    """
    n = len(matrix)
    left, right = matrix[0][0], matrix[n-1][n-1]

    def count_less_equal(mid):
        """Count elements <= mid using staircase from bottom-left"""
        count = 0
        row, col = n - 1, 0  # Start bottom-left
        while row >= 0 and col < n:
            if matrix[row][col] <= mid:
                count += row + 1  # All elements in this column up to row
                col += 1
            else:
                row -= 1
        return count

    while left < right:
        mid = (left + right) // 2
        if count_less_equal(mid) < k:
            left = mid + 1
        else:
            right = mid

    return left


matrix1 = [[1,5,9],[10,11,13],[12,13,15]]
print(f"Matrix: {matrix1}")
print(f"8th smallest: {kth_smallest(matrix1, 8)}")  # 13
print(f"1st smallest: {kth_smallest(matrix1, 1)}")  # 1

matrix2 = [[-5]]
print(f"\nMatrix: {matrix2}")
print(f"1st smallest: {kth_smallest(matrix2, 1)}")  # -5

print("\n[+] Kth smallest in sorted matrix complete!")
