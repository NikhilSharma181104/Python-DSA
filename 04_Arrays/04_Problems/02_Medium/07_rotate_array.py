"""
Problem: Rotate Array
Number: LeetCode #189
Link: https://leetcode.com/problems/rotate-array/
Difficulty: Medium
Companies: Amazon, Microsoft, Google
Pattern: Reversal Algorithm / In-place

Rotate array to the right by k steps in-place.

Test Cases:
1. nums=[1,2,3,4,5,6,7], k=3  -> [5,6,7,1,2,3,4]
2. nums=[-1,-100,3,99],  k=2  -> [3,99,-1,-100]
3. nums=[1,2],           k=3  -> [2,1]  (k > n, effective k=1)
"""

# ============================================================
# BRUTE FORCE
# Time: O(n*k) | Space: O(1)
# Rotate one step at a time — repeat k times
# ============================================================
def rotate_brute(arr, k):
    n = len(arr)
    k %= n
    for _ in range(k):
        last = arr[-1]
        for i in range(n - 1, 0, -1):
            arr[i] = arr[i-1]
        arr[0] = last
    return arr

# ============================================================
# BETTER — Extra Space
# Time: O(n) | Space: O(n)
# Improvement: place each element directly at its final position
# using a new array. Single pass, no shifting.
# ============================================================
def rotate_extra_space(arr, k):
    n = len(arr)
    k %= n
    return arr[-k:] + arr[:-k]

# ============================================================
# OPTIMAL — Reversal Algorithm
# Time: O(n) | Space: O(1)
# Improvement: same O(n) as extra space but in-place.
# Reverse all → reverse first k → reverse remaining.
# Three passes of swaps, no extra array needed.
# ============================================================
def rotate(arr, k):
    def reverse(lo, hi):
        while lo < hi:
            arr[lo], arr[hi] = arr[hi], arr[lo]
            lo += 1; hi -= 1

    n = len(arr)
    k %= n
    reverse(0, n - 1)   # Reverse entire array
    reverse(0, k - 1)   # Reverse first k elements
    reverse(k, n - 1)   # Reverse remaining elements
    return arr


print(rotate([1,2,3,4,5,6,7], 3))   # [5,6,7,1,2,3,4]
print(rotate([-1,-100,3,99], 2))     # [3,99,-1,-100]
print(rotate([1,2], 3))              # [2,1]
