"""
Spiral Traversal - Clockwise from outside in
Classic interview problem!

LeetCode: https://leetcode.com/problems/spiral-matrix/
Difficulty: Medium
Time: O(m x n), Space: O(1)
"""

matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9,  10, 11, 12],
    [13, 14, 15, 16]
]

# ============================================
# SPIRAL ORDER (Clockwise)
# ============================================

def spiral_order(matrix):
    """
    Traverse matrix in clockwise spiral order
    Use 4 boundaries: top, bottom, left, right

    Time: O(m x n), Space: O(1) excluding result
    """
    if not matrix:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        # Move right along top row
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1

        # Move down along right column
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1

        # Move left along bottom row
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1

        # Move up along left column
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1

    return result

print("Matrix:")
for row in matrix:
    print(row)
print("\nSpiral order:", spiral_order(matrix))

# ============================================
# SPIRAL MATRIX II - Fill matrix in spiral
# ============================================

def generate_spiral(n):
    """
    Generate n x n matrix filled with 1 to n^2 in spiral order

    LeetCode: https://leetcode.com/problems/spiral-matrix-ii/
    Time: O(n^2), Space: O(n^2)
    """
    # List comprehension: matrix = [[0] * n for _ in range(n)]
    matrix = []
    for i in range(n):
        matrix.append([0] * n)
    top, bottom, left, right = 0, n - 1, 0, n - 1
    num = 1

    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            matrix[top][j] = num
            num += 1
        top += 1

        for i in range(top, bottom + 1):
            matrix[i][right] = num
            num += 1
        right -= 1

        if top <= bottom:
            for j in range(right, left - 1, -1):
                matrix[bottom][j] = num
                num += 1
            bottom -= 1

        if left <= right:
            for i in range(bottom, top - 1, -1):
                matrix[i][left] = num
                num += 1
            left += 1

    return matrix

print("\n--- Spiral Matrix II (n=4) ---")
spiral = generate_spiral(4)
for row in spiral:
    print(row)

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Use 4 boundaries: top, bottom, left, right
[+] Shrink boundaries after each direction
[+] Check top <= bottom and left <= right before each direction
[+] Very common interview question
[+] LeetCode 54 (Spiral Matrix) and 59 (Spiral Matrix II)
"""

