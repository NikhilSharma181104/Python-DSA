"""
Rotate Image - Rotate n x n matrix 90 degrees clockwise in-place

LeetCode 48: https://leetcode.com/problems/rotate-image/
Difficulty: Medium
Companies: Amazon, Microsoft, Apple, Google
Time: O(n^2), Space: O(1)
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def rotate(matrix):
    """
    Step 1: Transpose (swap matrix[i][j] with matrix[j][i])
    Step 2: Reverse each row

    Time: O(n^2), Space: O(1) in-place
    """
    n = len(matrix)

    # Step 1: Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix

print("Before:")
for row in matrix:
    print(row)

rotate(matrix)
print("\nAfter 90 CW rotation:")
for row in matrix:
    print(row)

# Test 2
matrix2 = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
print("\nBefore:")
for row in matrix2:
    print(row)
rotate(matrix2)
print("After:")
for row in matrix2:
    print(row)

print("\n[+] Rotate image complete!")
