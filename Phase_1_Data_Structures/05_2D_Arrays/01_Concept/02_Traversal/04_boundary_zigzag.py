"""
Boundary Traversal and Zigzag Traversal
Outer ring aur alternate direction traversal

Time: O(m x n), Space: O(1)
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# ============================================
# BOUNDARY TRAVERSAL (Outer ring only)
# ============================================

def boundary_traversal(matrix):
    """
    Traverse only the outer boundary clockwise
    Time: O(m + n), Space: O(1)
    """
    if not matrix:
        return []

    rows, cols = len(matrix), len(matrix[0])
    result = []

    if rows == 1:
        return matrix[0]
    if cols == 1:
        col_result = []
        for i in range(rows):
            col_result.append(matrix[i][0])
        return col_result

    # Top row
    for j in range(cols):
        result.append(matrix[0][j])
    # Right column (skip top-right corner)
    for i in range(1, rows):
        result.append(matrix[i][cols - 1])
    # Bottom row (skip bottom-right corner, right to left)
    for j in range(cols - 2, -1, -1):
        result.append(matrix[rows - 1][j])
    # Left column (skip corners, bottom to top)
    for i in range(rows - 2, 0, -1):
        result.append(matrix[i][0])

    return result

print("Matrix:")
for row in matrix:
    print(row)
print("\nBoundary traversal:", boundary_traversal(matrix))

# ============================================
# ZIGZAG (BOUSTROPHEDON) TRAVERSAL
# ============================================

def zigzag_traversal(matrix):
    """
    Even rows: left to right
    Odd rows: right to left

    Time: O(m x n), Space: O(1)
    """
    result = []
    for i, row in enumerate(matrix):
        if i % 2 == 0:
            for val in row:           # Left to right
                result.append(val)
        else:
            for val in row[::-1]:     # Right to left
                result.append(val)
    return result

print("\n--- Zigzag Traversal ---")
print(zigzag_traversal(matrix))

# ============================================
# LAYER-BY-LAYER (Onion peeling)
# ============================================

def layer_traversal(matrix):
    """
    Print each layer (ring) separately
    Time: O(m x n), Space: O(1)
    """
    rows, cols = len(matrix), len(matrix[0])
    top, bottom, left, right = 0, rows - 1, 0, cols - 1
    layer = 0

    while top <= bottom and left <= right:
        layer_elements = []

        for j in range(left, right + 1):
            layer_elements.append(matrix[top][j])
        for i in range(top + 1, bottom + 1):
            layer_elements.append(matrix[i][right])
        if top < bottom:
            for j in range(right - 1, left - 1, -1):
                layer_elements.append(matrix[bottom][j])
        if left < right:
            for i in range(bottom - 1, top, -1):
                layer_elements.append(matrix[i][left])

        print(f"Layer {layer}: {layer_elements}")
        top += 1; bottom -= 1; left += 1; right -= 1
        layer += 1

print("\n--- Layer-by-Layer ---")
layer_traversal(matrix)


