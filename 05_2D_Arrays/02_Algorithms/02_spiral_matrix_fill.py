"""
Spiral Matrix Fill
LeetCode 59 — https://leetcode.com/problems/spiral-matrix-ii/

n×n matrix ko spiral order mein 1 to n² se fill karo.

Input:  n = 3
Output:
  [[1, 2, 3],
   [8, 9, 4],
   [7, 6, 5]]

Approach: 4 boundaries shrink karte jao
  top, bottom, left, right → inner layers mein jaate jao

Time: O(n²), Space: O(1) extra
"""

def generate_spiral(n):
    """
    4 direction boundaries:
      top=0, bottom=n-1, left=0, right=n-1

    Fill karo: left→right (top row), top→bottom (right col),
               right→left (bottom row), bottom→top (left col)
    Phir boundaries shrink karo.

    Time: O(n²), Space: O(1) extra
    """
    matrix = [[0] * n for _ in range(n)]
    top, bottom, left, right = 0, n-1, 0, n-1
    num = 1

    while top <= bottom and left <= right:
        # Left → Right (top row)
        for col in range(left, right + 1):
            matrix[top][col] = num; num += 1
        top += 1

        # Top → Bottom (right col)
        for row in range(top, bottom + 1):
            matrix[row][right] = num; num += 1
        right -= 1

        # Right → Left (bottom row)
        for col in range(right, left - 1, -1):
            matrix[bottom][col] = num; num += 1
        bottom -= 1

        # Bottom → Top (left col)
        for row in range(bottom, top - 1, -1):
            matrix[row][left] = num; num += 1
        left += 1

    return matrix

def print_matrix(m):
    for row in m: print(" ", row)

print("--- Spiral Matrix Fill ---")
print("n=3:")
print_matrix(generate_spiral(3))
# [[1,2,3],[8,9,4],[7,6,5]]

print("\nn=4:")
print_matrix(generate_spiral(4))

print("\nn=1:")
print_matrix(generate_spiral(1))
