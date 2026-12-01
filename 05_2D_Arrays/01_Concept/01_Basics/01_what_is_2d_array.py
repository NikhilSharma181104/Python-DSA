"""
What is a 2D Array?
Matrix ka introduction - rows aur columns wala array

Time: O(1) for access
Space: O(m x n) to store matrix
"""

# ============================================
# CREATING 2D ARRAYS
# ============================================

print("--- Creating 2D Arrays ---")

# Method 1: Direct initialization
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Direct:", matrix)

# Method 2: Zero matrix
rows, cols = 3, 4
# List comprehension: zeros = [[0] * cols for _ in range(rows)]
zeros = []
for i in range(rows):
    zeros.append([0] * cols)
print("Zeros:", zeros)

# Method 3: Identity matrix
n = 4
# List comprehension: identity = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
identity = []
for i in range(n):
    row = []
    for j in range(n):
        if i == j:
            row.append(1)
        else:
            row.append(0)
    identity.append(row)
print("Identity:")
for row in identity:
    print(row)

# Method 4: Sequential numbers
# List comprehension: seq = [[i * cols + j + 1 for j in range(cols)] for i in range(rows)]
seq = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(i * cols + j + 1)
    seq.append(row)
print("Sequential:")
for row in seq:
    print(row)

# WRONG way - all rows share same reference!
wrong = [[0] * 3] * 3
wrong[0][0] = 99
print("\nWrong way (shared rows):", wrong)  # All rows changed!

# Correct way
# List comprehension: correct = [[0] * 3 for _ in range(3)]
correct = []
for i in range(3):
    correct.append([0] * 3)
correct[0][0] = 99
print("Correct way:", correct)  # Only row 0 changed

# ============================================
# DIMENSIONS AND PROPERTIES
# ============================================

print("\n--- Dimensions ---")

matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

rows = len(matrix)
cols = len(matrix[0])
print(f"Rows: {rows}, Cols: {cols}")
print(f"Total elements: {rows * cols}")
print(f"Is square: {rows == cols}")

# ============================================
# ACCESSING ELEMENTS
# ============================================

print("\n--- Accessing Elements ---")

# Single element - O(1)
print(f"matrix[0][0] = {matrix[0][0]}")   # 1
print(f"matrix[1][2] = {matrix[1][2]}")   # 7
print(f"matrix[-1][-1] = {matrix[-1][-1]}")  # 12

# Entire row - O(1)
print(f"Row 0: {matrix[0]}")
print(f"Last row: {matrix[-1]}")

# Entire column - O(m)
# List comprehension: col_1 = [matrix[i][1] for i in range(rows)]
col_1 = []
for i in range(rows):
    col_1.append(matrix[i][1])
print(f"Column 1: {col_1}")

# ============================================
# MEMORY LAYOUT
# ============================================

"""
Python mein 2D array memory mein kuch aisa hota hai:

matrix -> [ptr0, ptr1, ptr2]
            |      |      |
           [1,2,3] [4,5,6] [7,8,9]

Row-major order: Row 0 pehle, phir Row 1, etc.
Access: matrix[row][col] = O(1) direct access
"""

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] 2D array = array of arrays
[+] Access: matrix[row][col] - O(1)
[+] Create with list comprehension (not * operator)
[+] rows = len(matrix), cols = len(matrix[0])
[+] Column access needs a loop - O(m)
"""

