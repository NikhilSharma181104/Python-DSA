"""
Problem: Replace Elements with Greatest Element on Right Side
Number: LeetCode #1299
Link: https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/
Difficulty: Easy
Companies: Amazon, Google
Pattern: Reverse Traversal

Replace every element with the greatest element to its right.
Replace the last element with -1.

Test Cases:
1. [17,18,5,4,6,1]  -> [18,6,6,6,1,-1]
2. [400]            -> [-1]
3. [1,2,3,4,5]      -> [2,3,4,5,-1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each index, scan all elements to its right to find the max
# ============================================================
def replace_elements_brute(arr):
    n = len(arr)
    result = arr[:]
    for i in range(n - 1):
        result[i] = max(arr[i+1:])   # O(n) scan for each index
    result[n - 1] = -1
    return result

# ============================================================
# OPTIMAL — Reverse Traversal
# Time: O(n) | Space: O(1)
# Improvement: traverse right to left, maintaining a running max.
# At each index: store current max_right as the answer, then update max_right.
# Eliminates the inner scan — single pass, in-place.
# ============================================================
def replace_elements(arr):
    max_right = -1

    for i in range(len(arr) - 1, -1, -1):
        new_max = max(max_right, arr[i])   # Update max before overwriting
        arr[i] = max_right                 # Replace with greatest to the right
        max_right = new_max

    return arr


print(replace_elements([17, 18, 5, 4, 6, 1]))  # [18, 6, 6, 6, 1, -1]
print(replace_elements([400]))                  # [-1]
print(replace_elements([1, 2, 3, 4, 5]))        # [2, 3, 4, 5, -1]
