"""
Problem: Find K Closest Elements
Number: LeetCode #658
Link: https://leetcode.com/problems/find-k-closest-elements/
Difficulty: Hard
Companies: Google, Amazon, Facebook, LinkedIn
Pattern: Binary Search + Two Pointers

Given a sorted array, find k elements closest to x.
Result must be sorted. Tie-break: prefer smaller element.

Test Cases:
1. arr=[1,2,3,4,5], k=4, x=3   -> [1,2,3,4]
2. arr=[1,2,3,4,5], k=4, x=-1  -> [1,2,3,4]
3. arr=[1,1,2,3,4], k=3, x=2   -> [1,2,3]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n log n) | Space: O(n)
# Sort all elements by distance to x, take first k, sort result
# ============================================================
def find_k_closest_brute(arr, k, x):
    sorted_by_dist = sorted(arr, key=lambda num: (abs(num - x), num))
    return sorted(sorted_by_dist[:k])

# ============================================================
# BETTER — Two Pointers from Both Ends
# Time: O(n - k) | Space: O(1)
# Improvement: start with the full array, shrink from the end that is
# farther from x. Stop when exactly k elements remain.
# ============================================================
def find_k_closest_two_pointers(arr, k, x):
    left, right = 0, len(arr) - 1
    while right - left + 1 > k:
        if abs(arr[left] - x) > abs(arr[right] - x):
            left += 1
        else:
            right -= 1
    return arr[left:right + 1]

# ============================================================
# OPTIMAL — Binary Search on Window Left Boundary
# Time: O(log(n-k) + k) | Space: O(k)
# Improvement: binary search for the left boundary of the k-element window.
# Compare arr[mid] vs arr[mid+k]: if arr[mid] is farther from x than arr[mid+k],
# shift window right. Otherwise keep or shift left.
# O(log(n-k)) search instead of O(n-k) pointer walk.
# ============================================================
def find_k_closest(arr, k, x):
    left, right = 0, len(arr) - k

    while left < right:
        mid = (left + right) // 2
        if x - arr[mid] > arr[mid + k] - x:
            left = mid + 1    # Right boundary is closer — shift window right
        else:
            right = mid       # Left boundary is closer or equal

    return arr[left:left + k]


print(find_k_closest([1, 2, 3, 4, 5], 4, 3))   # [1, 2, 3, 4]
print(find_k_closest([1, 2, 3, 4, 5], 4, -1))  # [1, 2, 3, 4]
print(find_k_closest([1, 1, 2, 3, 4], 3, 2))   # [1, 2, 3]
