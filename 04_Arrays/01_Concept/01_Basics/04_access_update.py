"""
Array Access and Update Operations
Element padhna aur badalna

Time: O(1) for both - direct index access
"""

arr = [10, 20, 30, 40, 50]
print("Array:", arr)

# ============================================
# ACCESS - Index se element padhna
# Time: O(1)
# ============================================

print("\n--- Access ---")
print("arr[0]:", arr[0])     # First
print("arr[2]:", arr[2])     # Middle
print("arr[-1]:", arr[-1])   # Last
print("arr[-2]:", arr[-2])   # Second last

# ============================================
# UPDATE - Element badalna
# Time: O(1)
# ============================================

print("\n--- Update ---")
arr[2] = 99
print("After arr[2] = 99:", arr)

arr[-1] = 0
print("After arr[-1] = 0:", arr)

# ============================================
# USEFUL PROPERTIES
# Time: O(1) for len, O(n) for min/max/sum
# ============================================

arr = [5, 2, 8, 1, 9, 3]
print("\n--- Properties ---")
print("len:", len(arr))       # O(1)
print("min:", min(arr))       # O(n)
print("max:", max(arr))       # O(n)
print("sum:", sum(arr))       # O(n)
print("count(8):", arr.count(8))   # O(n)
print("index(8):", arr.index(8))   # O(n)
print("8 in arr:", 8 in arr)       # O(n)

# ============================================
# SORT AND REVERSE
# ============================================

print("\n--- Sort & Reverse ---")
arr = [5, 2, 8, 1, 9]

arr.sort()                    # In-place, O(n log n)
print("sort():", arr)

arr.sort(reverse=True)        # Descending
print("sort(reverse=True):", arr)

arr.reverse()                 # In-place, O(n)
print("reverse():", arr)

print("sorted() new:", sorted([5, 2, 8, 1]))  # New array

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Find second largest element
# Input: arr = [3, 1, 4, 1, 5, 9, 2, 6]
# Output: 6
def second_largest(arr):
    max_val = sec_max = float('-inf')
    for i in arr:
        if i > max_val:
            sec_max = max_val
            max_val = i
        elif sec_max < i and sec_max != max_val:
            sec_max = i
    return sec_max


# Problem 2 (Easy): Replace every element with greatest on its right
# Input: arr = [17, 18, 5, 4, 6, 1]
# Output: [18, 6, 6, 6, 1, -1]
# LeetCode: https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/
def replace_with_greatest(arr):
    right_max = -1
    for i in range(len(arr) - 1, -1, -1):
        curr = arr[i]
        arr[i] = right_max
        right_max = max(right_max, curr)
    return arr

# TLE

