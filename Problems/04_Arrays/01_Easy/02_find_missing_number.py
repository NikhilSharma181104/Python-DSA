"""
Problem: Missing Number
Number: LeetCode #268
Link: https://leetcode.com/problems/missing-number/
Difficulty: Easy
Companies: Amazon, Microsoft, Bloomberg
Pattern: Math / XOR / Cyclic Sort

Given array containing n distinct numbers in range [0, n], find the missing one.

Test Cases:
1. [3,0,1]              -> 2
2. [0,1]                -> 2
3. [9,6,4,2,3,5,7,0,1]  -> 8
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each number 0..n, do a linear scan to check if it's present
# ============================================================
def find_missing_brute(arr):
    n = len(arr)
    for i in range(n + 1):
        if i not in arr:   # O(n) linear search each time
            return i

# ============================================================
# BETTER — Sorting
# Time: O(n log n) | Space: O(1)
# Improvement: sort the array, then scan for the first index
# where arr[i] != i. Avoids repeated linear searches.
# ============================================================
def find_missing_sort(arr):
    arr_copy = sorted(arr)
    for i in range(len(arr_copy)):
        if arr_copy[i] != i:
            return i
    return len(arr)

# ============================================================
# BETTER — Math Formula
# Time: O(n) | Space: O(1)
# Improvement: expected sum of 0..n = n*(n+1)/2.
# Subtract actual sum → missing number. Single pass.
# ============================================================
def find_missing_sum(arr):
    n = len(arr)
    return n * (n + 1) // 2 - sum(arr)

# ============================================================
# OPTIMAL — XOR
# Time: O(n) | Space: O(1)
# Improvement: XOR all indices 0..n with all array elements.
# Every number that appears cancels out (a^a=0), leaving the missing one.
# Same O(n) as math but no overflow risk for large n.
# ============================================================
def find_missing_xor(arr):
    xor = 0
    for i in range(len(arr) + 1):
        xor ^= i
    for num in arr:
        xor ^= num
    return xor


print(find_missing_xor([3, 0, 1]))              # 2
print(find_missing_xor([0, 1]))                  # 2
print(find_missing_xor([9,6,4,2,3,5,7,0,1]))    # 8
