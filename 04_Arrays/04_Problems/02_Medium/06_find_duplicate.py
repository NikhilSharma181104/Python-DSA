"""
Problem: Find the Duplicate Number
Number: LeetCode #287
Link: https://leetcode.com/problems/find-the-duplicate-number/
Difficulty: Medium
Companies: Amazon, Microsoft, Apple
Pattern: Floyd's Cycle Detection

Array of n+1 integers where each is in [1,n]. Find the duplicate.
Must not modify the array. O(1) extra space.

Test Cases:
1. [1,3,4,2,2]  -> 2
2. [3,1,3,4,2]  -> 3
3. [1,1]        -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Compare every pair of elements
# ============================================================
def find_duplicate_brute(arr):
    n = len(arr)
    for i in range(n):
        for j in range(i+1, n):
            if arr[i] == arr[j]:
                return arr[i]

# ============================================================
# BETTER — HashSet
# Time: O(n) | Space: O(n)
# Improvement: store seen elements. Return first element seen twice.
# ============================================================
def find_duplicate_set(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return num
        seen.add(num)

# ============================================================
# BETTER — Sort
# Time: O(n log n) | Space: O(1) — but modifies array
# Improvement: sort, then adjacent duplicates are neighbors.
# ============================================================
def find_duplicate_sort(arr):
    arr_copy = sorted(arr)
    for i in range(1, len(arr_copy)):
        if arr_copy[i] == arr_copy[i-1]:
            return arr_copy[i]

# ============================================================
# OPTIMAL — Floyd's Cycle Detection
# Time: O(n) | Space: O(1)
# Improvement: treat array as linked list (index i → arr[i]).
# Duplicate creates a cycle. Floyd's finds the cycle entrance = duplicate.
# No extra space, no array modification.
# ============================================================
def find_duplicate(arr):
    slow = fast = arr[0]

    # Phase 1: find intersection inside cycle
    while True:
        slow = arr[slow]
        fast = arr[arr[fast]]
        if slow == fast:
            break

    # Phase 2: find cycle entrance (= duplicate)
    slow = arr[0]
    while slow != fast:
        slow = arr[slow]
        fast = arr[fast]

    return slow


print(find_duplicate([1,3,4,2,2]))  # 2
print(find_duplicate([3,1,3,4,2]))  # 3
print(find_duplicate([1,1]))         # 1
