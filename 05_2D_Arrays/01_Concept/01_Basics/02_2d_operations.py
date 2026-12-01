"""
2D Array Operations - Slicing, insert, delete, update
Matrix pe basic operations

Time: O(1) for access/update, O(m x n) for full operations
"""

import copy

matrix = [
    [1,  2,  3,  4,  5],
    [6,  7,  8,  9,  10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20]
]

# ============================================
# SLICING
# ============================================

print("--- Slicing ---")
print("Original:")
for row in matrix:
    print(row)

# Slice rows
print("\nFirst 2 rows:", matrix[:2])
print("Last 2 rows:", matrix[-2:])
print("Middle rows:", matrix[1:3])

# Slice columns
print("\nFirst 3 cols:")
# List comprehension: for row in [r[:3] for r in matrix]:
result = []
for r in matrix:
    result.append(r[:3])
for row in result:
    print(row)

# Submatrix
print("\nSubmatrix [1:3][1:4]:")
# List comprehension: sub = [row[1:4] for row in matrix[1:3]]
sub = []
for row in matrix[1:3]:
    sub.append(row[1:4])
for row in sub:
    print(row)

# Diagonals
# List comprehension: main_diag = [matrix[i][i] for i in range(min(len(matrix), len(matrix[0])))]
main_diag = []
for i in range(min(len(matrix), len(matrix[0]))):
    main_diag.append(matrix[i][i])
print("\nMain diagonal:", main_diag)

# List comprehension: anti_diag = [matrix[i][len(matrix[0])-1-i] for i in range(min(len(matrix), len(matrix[0])))]
anti_diag = []
for i in range(min(len(matrix), len(matrix[0]))):
    anti_diag.append(matrix[i][len(matrix[0])-1-i])
print("Anti-diagonal:", anti_diag)

# ============================================
# UPDATE
# ============================================

print("\n--- Update ---")

# List comprehension: m = [row[:] for row in matrix]  # shallow copy of rows
m = []
for row in matrix:
    m.append(row[:])  # shallow copy of rows

# Update single element - O(1)
m[1][1] = 99
print(f"After m[1][1] = 99: row 1 = {m[1]}")

# Update entire row - O(n)
m[0] = [0] * len(m[0])
print(f"After zeroing row 0: {m[0]}")

# Update entire column - O(m)
for i in range(len(m)):
    m[i][0] = -1
print("After setting col 0 to -1:")
for row in m:
    print(row)

# ============================================
# INSERT ROW / COLUMN
# ============================================

print("\n--- Insert ---")

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Insert row at position - O(m)
new_row = [10, 11, 12]
m.insert(1, new_row)
print("After inserting row at index 1:")
for row in m:
    print(row)

# Insert column at position - O(m)
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i, row in enumerate(m):
    row.insert(1, 0)  # Insert 0 at col index 1
print("\nAfter inserting col at index 1:")
for row in m:
    print(row)

# ============================================
# DELETE ROW / COLUMN
# ============================================

print("\n--- Delete ---")

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Delete row - O(m)
del m[1]
print("After deleting row 1:")
for row in m:
    print(row)

# Delete column - O(m)
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in m:
    del row[1]  # Delete col index 1
print("\nAfter deleting col 1:")
for row in m:
    print(row)

# ============================================
# COPY (SHALLOW vs DEEP)
# ============================================

print("\n--- Shallow vs Deep Copy ---")

# ---- TRUE Shallow Copy (WRONG way for 2D arrays) ----
# list(original) or original[:] only copies the outer list.
# The inner lists (rows) are still SHARED between original and copy.
original = [[1, 2], [3, 4]]
shallow = list(original)       # only outer list is copied
shallow[0][0] = 99             # modifies the shared inner list!
print(f"True Shallow - original: {original}")  # CHANGED! -> [[99, 2], [3, 4]]
print(f"True Shallow - copy:     {shallow}")   # [[99, 2], [3, 4]]

# ---- Row-by-row copy (SAFE shallow copy for 2D arrays) ----
# row[:] creates a new copy of each row, so inner lists are NOT shared.
# This is the recommended way to copy a 2D array without deepcopy.
original = [[1, 2], [3, 4]]
# List comprehension: row_copy = [row[:] for row in original]
row_copy = []
for row in original:
    row_copy.append(row[:])    # each row is a new list
row_copy[0][0] = 99
print(f"\nRow-by-row copy - original: {original}")  # Unchanged -> [[1, 2], [3, 4]]
print(f"Row-by-row copy - copy:     {row_copy}")    # [[99, 2], [3, 4]]

# ---- Deep Copy (fully independent at all levels) ----
# Use copy.deepcopy() when you have 3D arrays or nested objects inside the matrix.
# For simple 2D arrays of numbers, row[:] is enough.
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0][0] = 99
print(f"\nDeep copy - original: {original}")  # Unchanged -> [[1, 2], [3, 4]]
print(f"Deep copy - copy:     {deep}")        # [[99, 2], [3, 4]]

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Row slicing: matrix[r1:r2]
[+] Column slicing: loop with row[c1:c2] for each row
[+] Submatrix: loop over matrix[r1:r2], slice row[c1:c2]
[+] Update element: O(1), row: O(n), column: O(m)
[+] Insert/delete row: O(m), column: O(m x n)
[+] list(matrix) or matrix[:] = TRUE shallow copy (inner rows shared - DANGEROUS for 2D)
[+] [row[:] for row in matrix] = row-by-row copy (safe for 2D arrays of numbers)
[+] copy.deepcopy() = fully independent copy (use for 3D arrays or nested objects)
"""

