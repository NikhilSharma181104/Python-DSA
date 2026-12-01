"""
List Comprehension
Concise way to create lists - Python ka superpower!

Syntax: [expression for item in iterable if condition]
Time: O(n), Space: O(n)
"""

# ============================================
# BASIC
# ============================================

print("--- Basic ---")

# Without comprehension
squares = []
for x in range(1, 6):
    squares.append(x ** 2)
print("Loop:", squares)

# With comprehension (same result, cleaner)
squares = [x ** 2 for x in range(1, 6)]
print("Comprehension:", squares)

# ============================================
# WITH CONDITION (filter)
# ============================================

print("\n--- With Condition ---")

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = [x for x in nums if x & 1 == 0]
print("Evens:", evens)

positives = [x for x in [-3, -1, 0, 2, 5] if x > 0]
print("Positives:", positives)

# ============================================
# TRANSFORM + FILTER
# ============================================

print("\n--- Transform + Filter ---")

words = ["hello", "world", "python", "hi"]

# Uppercase words longer than 3 chars
long_upper = [w.upper() for w in words if len(w) > 3]
print("Long words uppercased:", long_upper)

# ============================================
# NESTED (2D matrix)
# ============================================

print("\n--- Nested (2D) ---")

# Create 3x3 matrix
matrix = [[i * 3 + j + 1 for j in range(3)] for i in range(3)]
print("3x3 matrix:")
for row in matrix:
    print(row)

# Flatten 2D to 1D
flat = [val for row in matrix for val in row]
print("Flattened:", flat)

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Given list of numbers, return list of their absolute values
# Input: [-3, -1, 0, 2, -5]
# Output: [3, 1, 0, 2, 5]
def absolute_values(arr):
    return [abs(x) for x in arr]

# Problem 2 (Medium): Given list of strings, return only those that are palindromes
# Input: ["racecar", "hello", "level", "world", "madam"]
# Output: ["racecar", "level", "madam"]
def filter_palindromes(words):
    return [x for x in words if x == x[::-1]]

# --- Solutions ---
"""
def absolute_values(arr):
    return [abs(x) for x in arr]

def filter_palindromes(words):
    return [w for w in words if w == w[::-1]]
"""

