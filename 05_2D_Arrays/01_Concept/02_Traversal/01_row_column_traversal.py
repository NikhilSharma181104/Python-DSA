"""
Row-wise and Column-wise Traversal
Sabse basic 2D traversal patterns

Time: O(m x n), Space: O(1)
"""

matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9,  10, 11, 12]
]

for row in matrix:
    print(row)

print()

rows = len(matrix)
cols = len(matrix[0])

# ============================================
# ROW-WISE TRAVERSAL
# ============================================

print("--- Row-wise Traversal ---")

# Method 1: Direct
for row in matrix:
    for val in row:
        print(val, end=" ")
print()

# Method 2: With indices
print("\nWith indices:")
for i in range(rows):
    for j in range(cols):
        print(f"[{i}][{j}]={matrix[i][j]}", end="  ")
    print()

# ============================================
# COLUMN-WISE TRAVERSAL
# ============================================

print("\n--- Column-wise Traversal ---")

for j in range(cols):
    for i in range(rows):
        print(matrix[i][j], end=" ")
print()

# ============================================
# REVERSE TRAVERSALS
# ============================================

print("\n--- Reverse Row-wise (Right to Left) ---")
for row in matrix:
    for val in row[::-1]:   # row[::-1] reverses the row - easy to read
        print(val, end=" ")
print()

print("\n--- Bottom to Top ---")
for i in range(rows - 1, -1, -1):
    for j in range(cols):
        print(matrix[i][j], end=" ")
print()

# ============================================
# PRACTICAL: SUM, MAX, MIN
# ============================================

print("\n--- Row Sums ---")
for i, row in enumerate(matrix):
    print(f"Row {i}: {sum(row)}")

print("\n--- Column Sums ---")
for j in range(cols):
    col_sum = 0
    for i in range(rows):
        col_sum += matrix[i][j]
    print(f"Col {j}: {col_sum}")

total = 0
for row in matrix:
    for val in row:
        total += val
print(f"\nTotal sum: {total}")

max_val = matrix[0][0]
min_val = matrix[0][0]
for row in matrix:
    for val in row:
        if val > max_val:
            max_val = val
        if val < min_val:
            min_val = val
print(f"Max element: {max_val}")
print(f"Min element: {min_val}")

