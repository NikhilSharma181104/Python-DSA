"""
Problem: Next Permutation
Number: LeetCode #31
Link: https://leetcode.com/problems/next-permutation/
Difficulty: Medium
Companies: Google, Amazon, Microsoft, Facebook
Pattern: Reverse Traversal + Two Pointers

Rearrange array into the next lexicographically greater permutation in-place.
If already the largest, wrap around to the smallest (sorted ascending).

Test Cases:
1. [1,2,3]  -> [1,3,2]
2. [3,2,1]  -> [1,2,3]  (largest -> wrap to smallest)
3. [1,1,5]  -> [1,5,1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n! * n) | Space: O(n!)
# Generate all permutations in sorted order, find current, return next
# ============================================================
from itertools import permutations

def next_permutation_brute(arr):
    perms = sorted(set(permutations(arr)))
    idx = perms.index(tuple(arr))
    if idx + 1 < len(perms):
        return list(perms[idx + 1])
    return list(perms[0])   # Wrap around

# ============================================================
# BETTER — Find Next via Sorting Suffix
# Time: O(n log n) | Space: O(1)
# Improvement: find the rightmost pivot (arr[i] < arr[i+1]).
# Swap with next greater element from right, then sort the suffix.
# Correct but sorting suffix is O(n log n).
# ============================================================
def next_permutation_sort(arr):
    n = len(arr)
    pivot = -1
    for i in range(n - 2, -1, -1):
        if arr[i] < arr[i + 1]:
            pivot = i
            break
    if pivot == -1:
        arr.sort()
        return arr
    for i in range(n - 1, pivot, -1):
        if arr[i] > arr[pivot]:
            arr[i], arr[pivot] = arr[pivot], arr[i]
            break
    arr[pivot + 1:] = sorted(arr[pivot + 1:])   # O(n log n)
    return arr

# ============================================================
# OPTIMAL — Reverse Suffix Instead of Sort
# Time: O(n) | Space: O(1)
# Improvement: after swapping the pivot, the suffix is already in
# descending order → reversing it (O(n)) gives ascending order.
# No sort needed. Three linear passes total.
# ============================================================
def next_permutation(arr):
    n = len(arr)
    pivot = -1

    for i in range(n - 2, -1, -1):
        if arr[i] < arr[i + 1]:
            pivot = i
            break

    if pivot == -1:
        arr.reverse()
        return arr

    for i in range(n - 1, pivot, -1):
        if arr[i] > arr[pivot]:
            arr[i], arr[pivot] = arr[pivot], arr[i]
            break

    arr[pivot + 1:] = arr[pivot + 1:][::-1]   # Reverse suffix — O(n)
    return arr


print(next_permutation([1, 2, 3]))   # [1,3,2]
print(next_permutation([3, 2, 1]))   # [1,2,3]
print(next_permutation([1, 1, 5]))   # [1,5,1]
