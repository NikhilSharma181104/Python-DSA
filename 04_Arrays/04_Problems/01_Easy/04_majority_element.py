"""
Problem: Majority Element
Number: LeetCode #169
Link: https://leetcode.com/problems/majority-element/
Difficulty: Easy
Companies: Amazon, Microsoft, Adobe
Pattern: Boyer-Moore Voting Algorithm

Test Cases:
1. [3,2,3]           -> 3
2. [2,2,1,1,1,2,2]   -> 2
3. [1]               -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Count occurrences of each element, return the one > n/2
# ============================================================
def majority_element_brute(arr):
    n = len(arr)
    for num in arr:
        if arr.count(num) > n // 2:
            return num

# ============================================================
# BETTER — HashMap
# Time: O(n) | Space: O(n)
# Improvement: count frequencies in one pass using a hash map.
# Return element whose count exceeds n/2.
# ============================================================
def majority_element_hash(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
        if freq[num] > len(arr) // 2:
            return num

# ============================================================
# BETTER — Sorting
# Time: O(n log n) | Space: O(1)
# Improvement: sort the array. Majority element always occupies middle index.
# ============================================================
def majority_element_sort(arr):
    arr.sort()
    return arr[len(arr) // 2]

# ============================================================
# OPTIMAL — Boyer-Moore Voting
# Time: O(n) | Space: O(1)
# Improvement: cancel out different votes. Majority element always survives
# because it appears more than all others combined.
# ============================================================
def majority_element(arr):
    candidate = None
    count = 0
    for num in arr:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate


print(majority_element([3, 2, 3]))              # 3
print(majority_element([2, 2, 1, 1, 1, 2, 2])) # 2
print(majority_element([1]))                    # 1
