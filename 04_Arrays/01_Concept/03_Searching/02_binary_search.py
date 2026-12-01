"""
Binary Search - Theory
Sorted array mein O(log n) search

Key Idea: Har step mein search space half kar do
Requirement: Array MUST be sorted
"""

# ============================================
# HOW IT WORKS
# ============================================

"""
Array: [1, 3, 5, 7, 9, 11, 13, 15]
Target: 7

Step 1: left=0, right=7, mid=3 -> arr[3]=7 -> FOUND!

Array: [1, 3, 5, 7, 9, 11, 13, 15]
Target: 11

Step 1: left=0, right=7, mid=3 -> arr[3]=7  < 11 -> left = mid+1 = 4
Step 2: left=4, right=7, mid=5 -> arr[5]=11 = 11 -> FOUND!

Har step mein half elements eliminate ho jaate hain
n=1000 -> ~10 steps only!
"""

# ============================================
# ITERATIVE (Preferred)
# Time: O(log n), Space: O(1)
# ============================================

def binary_search(arr, target):
    """
    Time: O(log n), Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid          # Found
        elif arr[mid] < target:
            left = mid + 1      # Right half mein dhundo
        else:
            right = mid - 1     # Left half mein dhundo

    return -1  # Not found

arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
print("Array:", arr)
print("Search 13:", binary_search(arr, 13))   # 6
print("Search 6:", binary_search(arr, 6))     # -1

# ============================================
# RECURSIVE
# Time: O(log n), Space: O(log n) - call stack
# ============================================

def binary_search_recursive(arr, target, left, right):
    """
    Time: O(log n), Space: O(log n)
    """
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

arr = [2, 4, 6, 8, 10, 12, 14, 16]
print("\nArray:", arr)
print("Search 10 (recursive):", binary_search_recursive(arr, 10, 0, len(arr) - 1))  # 4

# ============================================
# COMPLEXITY
# ============================================

"""
                Iterative   Recursive
Time:           O(log n)    O(log n)
Space:          O(1)        O(log n)  <- call stack

vs Linear Search:
n = 1,000     -> Binary: ~10 steps  | Linear: 1000 steps
n = 1,000,000 -> Binary: ~20 steps  | Linear: 1,000,000 steps

WHEN TO USE:
[+] Array is sorted
[+] Need fast repeated searches
[+] Large arrays

WHEN NOT TO USE:
[-] Unsorted array (use linear search)
[-] Array changes frequently (re-sort cost)
"""


