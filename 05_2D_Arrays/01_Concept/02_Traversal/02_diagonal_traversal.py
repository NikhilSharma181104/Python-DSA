"""
Diagonal Traversal of 2D Matrix
Main diagonal, anti-diagonal, all diagonals

Time: O(m x n), Space: O(1)
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    print(row)
print()

rows = len(matrix)
cols = len(matrix[0])

# ============================================
# MAIN DIAGONAL (top-left to bottom-right)
# ============================================

print("--- Main Diagonal ---")
# Only exists for min(rows, cols) elements
# List comprehension: main_diag = [matrix[i][i] for i in range(min(rows, cols))]
main_diag = []
for i in range(min(rows, cols)):
    main_diag.append(matrix[i][i])
print(main_diag)

# ============================================
# ANTI-DIAGONAL (top-right to bottom-left)
# ============================================

print("\n--- Anti-Diagonal ---")
# List comprehension: anti_diag = [matrix[i][cols - 1 - i] for i in range(min(rows, cols))]
anti_diag = []
for i in range(min(rows, cols)):
    anti_diag.append(matrix[i][cols - 1 - i])
print(anti_diag)

# ============================================
# ALL DIAGONALS (top-left to bottom-right)
# ============================================

print("\n--- All Diagonals (top-left to bottom-right) ---")

def all_diagonals(matrix):
    """
    Print all diagonals going top-left to bottom-right
    Time: O(m x n), Space: O(m + n)
    """
    rows, cols = len(matrix), len(matrix[0])
    diagonals = {}

    for i in range(rows):
        for j in range(cols):
            key = i - j  # Same diagonal = same (i - j)
            if key not in diagonals:
                diagonals[key] = []
            diagonals[key].append(matrix[i][j])

    for key in sorted(diagonals):
        print(f"Diagonal {key}: {diagonals[key]}")

all_diagonals(matrix)

# ============================================
# ALL ANTI-DIAGONALS (top-right to bottom-left)
# ============================================

print("\n--- All Anti-Diagonals ---")

def all_anti_diagonals(matrix):
    """
    Time: O(m x n), Space: O(m + n)
    """
    rows, cols = len(matrix), len(matrix[0])
    diagonals = {}

    for i in range(rows):
        for j in range(cols):
            key = i + j  # Same anti-diagonal = same (i + j)
            if key not in diagonals:
                diagonals[key] = []
            diagonals[key].append(matrix[i][j])

    for key in sorted(diagonals):
        print(f"Anti-diagonal {key}: {diagonals[key]}")

all_anti_diagonals(matrix)

# ============================================
# DIAGONAL TRAVERSE - ZIGZAG (LeetCode 498)
# ============================================

print("\n--- Diagonal Traverse Zigzag (LeetCode 498) ---")

def diagonal_traverse(matrix):
    """
    Traverse all anti-diagonals in zigzag order.
    - Even diagonals (0, 2, 4...): go UP (bottom-left to top-right)
    - Odd diagonals  (1, 3, 5...): go DOWN (top-right to bottom-left)

    Key: elements on same anti-diagonal share same (i + j) value

    Time: O(m x n), Space: O(m x n)

    Example:
    [[1,2,3],        Output: [1, 2, 4, 7, 5, 3, 6, 8, 9]
     [4,5,6],
     [7,8,9]]
    """
    if not matrix:
        return []

    rows, cols = len(matrix), len(matrix[0])

    # Step 1: Group elements by their anti-diagonal (i + j)
    diagonals = {}
    for i in range(rows):
        for j in range(cols):
            key = i + j
            if key not in diagonals:
                diagonals[key] = []
            diagonals[key].append(matrix[i][j])

    # Step 2: Build result, reversing every even-indexed diagonal
    result = []
    for key in sorted(diagonals):
        if key % 2 == 0:
            # Even diagonal: go UP (reverse the collected order)
            for val in reversed(diagonals[key]):
                result.append(val)
        else:
            # Odd diagonal: go DOWN (keep collected order)
            for val in diagonals[key]:
                result.append(val)

    return result

test = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Matrix:")
for row in test:
    print(row)
print("Zigzag diagonal:", diagonal_traverse(test))
# Expected: [1, 2, 4, 7, 5, 3, 6, 8, 9]

test2 = [[1, 2], [3, 4]]
print("\nMatrix:", test2)
print("Zigzag diagonal:", diagonal_traverse(test2))
# Expected: [1, 2, 3, 4]

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Main diagonal: matrix[i][i]
[+] Anti-diagonal: matrix[i][cols-1-i]
[+] All diagonals: group by (i - j)
[+] All anti-diagonals: group by (i + j)
[+] Zigzag diagonal traverse: group by (i + j), reverse even-indexed groups
[+] Used in: DP problems, matrix chain multiplication
[+] LeetCode 498 - Diagonal Traverse
"""
