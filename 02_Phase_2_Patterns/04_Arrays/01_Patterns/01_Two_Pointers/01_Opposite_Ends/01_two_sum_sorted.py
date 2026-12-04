"""
Two Sum II - Input Array Is Sorted
LeetCode 167: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Difficulty: Medium

Sorted array, find two numbers that add to target. Return 1-indexed.

Test Cases:
1. numbers=[2,7,11,15], target=9  -> [1,2]
2. numbers=[2,3,4], target=6      -> [1,3]
3. numbers=[-1,0], target=-1      -> [1,2]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Check every pair
# ============================================================
def two_sum_brute(numbers, target):
    n = len(numbers)
    for i in range(n):
        for j in range(i+1, n):
            if numbers[i] + numbers[j] == target:
                return [i+1, j+1]
    return []

# ============================================================
# BETTER — Binary Search
# Time: O(n log n) | Space: O(1)
# Improvement: for each element, binary search for its complement.
# Sorted array makes binary search possible.
# ============================================================
def two_sum_binary(numbers, target):
    def binary_search(arr, target, left):
        right = len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
    for i in range(len(numbers)):
        complement = target - numbers[i]
        j = binary_search(numbers, complement, i + 1)
        if j != -1:
            return [i + 1, j + 1]
    return []

# ============================================================
# OPTIMAL — Two Pointers
# Time: O(n) | Space: O(1)
# Improvement: start from both ends. If sum too small → move left right.
# If sum too large → move right left. Sorted order guarantees correctness.
# ============================================================
def two_sum(numbers, target):
    left, right = 0, len(numbers) - 1

    while left < right:
        s = numbers[left] + numbers[right]
        if s == target:
            return [left + 1, right + 1]
        elif s < target:
            left += 1
        else:
            right -= 1

    return []


print(two_sum([2,7,11,15], 9))   # [1,2]
print(two_sum([2,3,4], 6))       # [1,3]
print(two_sum([-1,0], -1))       # [1,2]
