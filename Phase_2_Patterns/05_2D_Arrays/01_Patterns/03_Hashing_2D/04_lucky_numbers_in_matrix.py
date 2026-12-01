"""
Lucky Numbers in a Matrix

LeetCode 1380: https://leetcode.com/problems/lucky-numbers-in-a-matrix/
Difficulty: Easy

Problem:
A lucky number is an element that is the minimum of its row
AND the maximum of its column.

Input: matrix = [[3,7,8],[9,11,13],[15,16,17]]
Output: [15]
Explanation: 15 is min of row 2 and max of col 0

Input: matrix = [[1,10,4,2],[9,3,8,7],[15,16,17,12]]
Output: [12]

Time: O(m x n), Space: O(m + n)
"""

def lucky_numbers(matrix):
    """
    For each row find min, for each col find max.
    Intersection = lucky numbers.

    Time: O(m x n), Space: O(m + n)
    """
    # Min of each row
    row_mins = set(min(row) for row in matrix)

    # Max of each column
    col_maxs = set(max(matrix[i][j] for i in range(len(matrix)))
                   for j in range(len(matrix[0])))

    # Lucky = in both sets
    return list(row_mins & col_maxs)


matrix1 = [[3,7,8],[9,11,13],[15,16,17]]
print(f"Matrix 1: {matrix1}")
print(f"Lucky numbers: {lucky_numbers(matrix1)}")  # [15]

matrix2 = [[1,10,4,2],[9,3,8,7],[15,16,17,12]]
print(f"\nMatrix 2:")
for row in matrix2:
    print(f"  {row}")
print(f"Lucky numbers: {lucky_numbers(matrix2)}")  # [12]

matrix3 = [[7,8],[1,2]]
print(f"\nMatrix 3: {matrix3}")
print(f"Lucky numbers: {lucky_numbers(matrix3)}")  # [7]

print("\n[+] Lucky numbers complete!")
