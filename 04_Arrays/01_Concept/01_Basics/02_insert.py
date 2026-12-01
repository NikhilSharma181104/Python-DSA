"""
Array Insertion Operations
Element add karne ke different ways

Time: O(1) for append, O(n) for insert at position
"""

arr = [10, 20, 30, 40, 50]
print("Original:", arr)

# ============================================
# APPEND - End mein add (Most common)
# Time: O(1) amortized
# ============================================

arr.append(60)
print("\nappend(60):", arr)

# ============================================
# INSERT - Specific position pe
# Time: O(n) - elements shift karne padte hain
# ============================================

arr.insert(2, 25)   # index 2 pe 25 insert
print("insert(2, 25):", arr)

arr.insert(0, 5)    # beginning mein insert (slowest)
print("insert(0, 5):", arr)

# ============================================
# EXTEND - Multiple elements ek saath add
# Time: O(k) where k = elements being added
# ============================================

arr.extend([70, 80])
print("extend([70, 80]):", arr)

# + operator (creates new array)
arr2 = [1, 2, 3]
arr3 = arr2 + [4, 5]
print("\narr2 + [4,5]:", arr3)  # New array, original unchanged

# ============================================
# COMPLEXITY SUMMARY
# ============================================

"""
append(x)       O(1)  - End mein add
insert(0, x)    O(n)  - Beginning mein add (worst)
insert(i, x)    O(n)  - Middle mein add
extend(list)    O(k)  - k elements add
arr + arr2      O(n+m)- New array banata hai
"""

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Append elements from 1 to n to empty array
# Input: n = 5
# Output: [1, 2, 3, 4, 5]
def build_array(n):
    arr = []
    for i in range(1, n + 1):
        arr.append(i)
    
    return arr

# Problem 2 (Medium): Insert element at correct position in sorted array
# Input: arr = [1, 3, 5, 7], val = 4
# Output: [1, 3, 4, 5, 7]
# LeetCode: https://leetcode.com/problems/search-insert-position/
def insert_sorted(arr, val):
    for i in range(len(arr)):
        if arr[i] >= val:
            arr.insert(i, val)
            return arr
    arr.append(val)
    return arr

