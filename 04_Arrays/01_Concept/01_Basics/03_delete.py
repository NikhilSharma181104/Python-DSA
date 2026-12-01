"""
Array Deletion Operations
Element remove karne ke different ways

Time: O(1) for pop from end, O(n) for others
"""

arr = [10, 20, 30, 40, 50, 30]
print("Original:", arr)

# ============================================
# REMOVE - Value se remove (first occurrence)
# Time: O(n) - search + shift
# ============================================

arr.remove(30)   # Sirf pehla 30 remove hoga
print("\nremove(30):", arr)

# ============================================
# POP - Index se remove
# Time: O(1) for last, O(n) for others
# ============================================

last = arr.pop()        # Last element remove (fast)
print("pop():", arr, "| removed:", last)

arr.pop(1)              # Index 1 remove (slow - shift)
print("pop(1):", arr)

# ============================================
# DEL - Index ya slice delete
# Time: O(n)
# ============================================

arr = [10, 20, 30, 40, 50]
del arr[2]
print("\ndel arr[2]:", arr)

# ============================================
# CLEAR - Sab remove
# Time: O(1)
# ============================================

temp = [1, 2, 3]
temp.clear()
print("clear():", temp)

# ============================================
# COMPLEXITY SUMMARY
# ============================================

"""
pop()       O(1)  - Last element remove (fast!)
pop(i)      O(n)  - Middle element remove
remove(x)   O(n)  - Value se remove
del arr[i]  O(n)  - Index se delete
clear()     O(1)  - Sab clear
"""

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Remove all occurrences of a value
# Input: arr = [3, 2, 2, 3], val = 3
# Output: [2, 2]
# LeetCode: https://leetcode.com/problems/remove-element/
def remove_all(arr, val):
    while val in arr:
        arr.remove(val)
    return arr

# Problem 2 (Medium): Remove duplicates from sorted array in-place
# Input: arr = [1, 1, 2, 2, 3]
# Output: [1, 2, 3] (length = 3)
# LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
def remove_duplicates(arr):
    i = 0
    for j in range(1,len(arr)): 
        if arr[j] != arr[i]:
            i+=1
            arr[i] = arr[j]

    return i + 1


