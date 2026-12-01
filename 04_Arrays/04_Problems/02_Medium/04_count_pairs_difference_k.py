"""
Problem: K-diff Pairs in an Array / Count Pairs with Difference K
Number: LeetCode #532
Link: https://leetcode.com/problems/k-diff-pairs-in-an-array/
Also on GFG: https://www.geeksforgeeks.org/count-pairs-difference-equal-k/
Difficulty: Medium
Companies: Amazon, Flipkart, Paytm
Pattern: Hashing / Two Pointers

Count unique pairs (i,j) where |nums[i] - nums[j]| = k.

Test Cases:
1. nums=[3,1,4,1,5], k=2  -> 2  (pairs: (1,3),(3,5))
2. nums=[1,2,3,4,5], k=1  -> 4
3. nums=[1,3,1,5,4], k=0  -> 1  (pair: (1,1))
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(n) for result set
# Try every pair, use a set to avoid counting duplicate pairs
# ============================================================
def find_pairs_brute(nums, k):
    if k < 0:
        return 0
    result = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if abs(nums[i] - nums[j]) == k:
                result.add((min(nums[i], nums[j]), max(nums[i], nums[j])))
    return len(result)

# ============================================================
# BETTER — Sort + Two Pointers
# Time: O(n log n) | Space: O(1)
# Improvement: sort the array, use two pointers.
# If diff < k → advance right. If diff > k → advance left.
# Sorted order handles duplicates cleanly.
# ============================================================
def find_pairs_two_pointers(nums, k):
    if k < 0:
        return 0
    nums.sort()
    left, right, count = 0, 1, 0
    n = len(nums)
    while right < n:
        diff = nums[right] - nums[left]
        if diff == k:
            count += 1
            left += 1; right += 1
        elif diff < k:
            right += 1
        else:
            left += 1
            if left == right:
                right += 1
    return count

# ============================================================
# OPTIMAL — HashMap
# Time: O(n) | Space: O(n)
# Improvement: build frequency map in one pass.
# For k>0: check if num+k exists in map (O(1) lookup).
# For k=0: check if frequency > 1.
# Single pass over unique keys — faster than sorting.
# ============================================================
def find_pairs_hashing(nums, k):
    if k < 0:
        return 0
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    count = 0
    for num in freq:
        if k == 0:
            if freq[num] > 1:
                count += 1
        else:
            if num + k in freq:
                count += 1
    return count


print(find_pairs_hashing([3,1,4,1,5], 2))   # 2
print(find_pairs_hashing([1,2,3,4,5], 1))   # 4
print(find_pairs_hashing([1,3,1,5,4], 0))   # 1
