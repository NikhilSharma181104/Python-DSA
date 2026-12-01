"""
Problem: Floor and Ceil in Sorted Array
Number: GFG
Link: https://www.geeksforgeeks.org/floor-in-a-sorted-array/
Difficulty: Easy
Companies: Amazon, Microsoft, Adobe
Pattern: Binary Search

Floor: largest element <= target
Ceil:  smallest element >= target

Test Cases:
1. arr=[1,2,8,10,11,12,19], target=5  -> floor=2,  ceil=8
2. arr=[1,2,8,10,11,12,19], target=8  -> floor=8,  ceil=8  (exact match)
3. arr=[1,2,8,10,11,12,19], target=20 -> floor=19, ceil=-1  (no ceil exists)
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) | Space: O(1)
# Linear scan — track the best floor and ceil seen so far
# ============================================================
def find_floor_brute(arr, target):
    result = -1
    for num in arr:
        if num <= target:
            result = num   # Keep updating — last valid is the largest <= target
    return result

def find_ceil_brute(arr, target):
    result = -1
    for num in arr:
        if num >= target:
            return num     # First valid in sorted array is the smallest >= target
    return result

# ============================================================
# OPTIMAL — Binary Search
# Time: O(log n) | Space: O(1)
# Improvement: sorted array → binary search halves the space each step.
# Floor: move right when arr[mid] <= target (record candidate), else go left.
# Ceil:  move left when arr[mid] >= target (record candidate), else go right.
# ============================================================
def find_floor(arr, target):
    left, right, result = 0, len(arr) - 1, -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            result = arr[mid]   # Valid floor candidate — try to find larger
            left = mid + 1
        else:
            right = mid - 1
    return result

def find_ceil(arr, target):
    left, right, result = 0, len(arr) - 1, -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] >= target:
            result = arr[mid]   # Valid ceil candidate — try to find smaller
            right = mid - 1
        else:
            left = mid + 1
    return result


arr = [1, 2, 8, 10, 11, 12, 19]
print(find_floor(arr, 5),  find_ceil(arr, 5))   # 2,  8
print(find_floor(arr, 8),  find_ceil(arr, 8))   # 8,  8
print(find_floor(arr, 20), find_ceil(arr, 20))  # 19, -1
