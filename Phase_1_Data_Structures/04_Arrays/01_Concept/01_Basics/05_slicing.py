"""
Array Slicing
arr[start:end:step] - Array ka part nikalna

Time: O(k) where k = slice size
Space: O(k) - creates new array
"""

arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
print("Array:", arr)

# ============================================
# BASIC SYNTAX: arr[start:end:step]
# start - inclusive, end - exclusive
# ============================================

print("\n--- Basic ---")
print("arr[2:5]:", arr[2:5])     # [30, 40, 50]
print("arr[:4]:", arr[:4])       # [10, 20, 30, 40]
print("arr[5:]:", arr[5:])       # [60, 70, 80, 90]
print("arr[::2]:", arr[::2])     # [10, 30, 50, 70, 90] every 2nd
print("arr[::-1]:", arr[::-1])   # Reverse [90, 80, 70, 60, 50, 40, 30, 20, 10]

# ============================================
# NEGATIVE INDEXING
# ============================================

print("\n--- Negative ---")
print("arr[-3:]:", arr[-3:])     # Last 3: [70, 80, 90]
print("arr[:-2]:", arr[:-2])     # All except last 2
print("arr[-5:-2]:", arr[-5:-2]) # [50, 60, 70]

# ============================================
# SLICING CREATES A COPY (deep)
# ============================================

print("\n--- Copy Behavior ---")
original = [1, 2, 3, 4, 5]
sliced = original[1:4]
sliced[0] = 99
print("original:", original)  # Unchanged
print("sliced:", sliced)

# ============================================
# SHALLOW vs DEEP COPY
# ============================================

import copy

# Shallow - fine for 1D
a = [1, 2, 3]
b = a[:]
b[0] = 99
print("\n1D shallow - original:", a)  # Unchanged [1, 2, 3]
print("1D shallow - sliced:", b)  # [99, 2, 3]

# Shallow - problem for nested
a = [[1, 2], [3, 4]]
b = a[:]
b[0][0] = 99
print("2D shallow - original:", a)   # Changed! (shared inner list)
print("2D shallow - sliced:", b)     # [[99, 2], [3, 4]]

# Deep copy - always safe for nested
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0][0] = 99
print("2D deep - original:", a)      # Unchanged [[1, 2], [3, 4]]
print("2D deep - deepcopy:", b)      # [[99, 2], [3, 4]]

# ============================================
# COMMON PATTERNS
# ============================================

data = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("\n--- Common Patterns ---")
print("First half:", data[:len(data)//2])
print("Second half:", data[len(data)//2:])
print("Without first:", data[1:])
print("Without last:", data[:-1])
print("Middle:", data[1:-1])

# ============================================
# RULES TO REMEMBER
# ============================================

"""
SLICING MENTAL MODEL: arr[start : end : step]
"Start from start, move with step, stop BEFORE end"

-----------------------------------------------
RULE 1: step decides DIRECTION
-----------------------------------------------
step = +1 (default) → move RIGHT ➡️
step = -1           → move LEFT  ⬅️

-----------------------------------------------
RULE 2: start and end must MATCH the direction
-----------------------------------------------
step is +ve → start < end  (go right)
step is -ve → start > end  (go left)
If they don't match → result is []

-----------------------------------------------
RULE 3: Ask 3 questions before slicing
-----------------------------------------------
1. Where do I start?     → start index
2. Which direction?      → step > 0: right | step < 0: left
3. Where do I stop?      → stop just BEFORE end

-----------------------------------------------
EXAMPLES
-----------------------------------------------
arr = [1, 2, 3, 4, 5, 6]
       0  1  2  3  4  5

arr[1:4]      → start=1, go right, stop before 4 → [2, 3, 4]  ✅
arr[4:1]      → start=4, go right, stop before 1 → []         ❌ wrong direction
arr[4:1:-1]   → start=4, go left,  stop before 1 → [5, 4, 3]  ✅
arr[1:4:-1]   → start=1, go left,  stop before 4 → []         ❌ wrong direction

-----------------------------------------------
NEGATIVE INDEX EXAMPLE
-----------------------------------------------
arr[-2:-5]    → -2=index 4, -5=index 1, step=+1 (right)
              → trying to go right but end(1) < start(4) → []  ❌

arr[-2:-5:-1] → start=4, go left, stop before index 1
              → path: 4 → 3 → 2 → [5, 4, 3]                   ✅

-----------------------------------------------
ONE-LINE RULE
-----------------------------------------------
Step controls direction. Start and end must match that direction.
"""

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Rotate array right by k using slicing
# Input: arr = [1, 2, 3, 4, 5], k = 2
# Output: [4, 5, 1, 2, 3]
def rotate_right(arr, k):
    k = k%len(arr)
    return arr[-k:] + arr[:-k]
    pass

# Problem 2 (Easy): Check if array is palindrome using slicing
# Input: arr = [1, 2, 3, 2, 1]
# Output: True
def is_palindrome(arr):
    return arr == arr[::-1]


