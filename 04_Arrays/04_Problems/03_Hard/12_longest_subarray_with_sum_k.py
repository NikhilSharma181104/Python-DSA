"""
Problem: Longest Subarray with Sum K (with negatives)
Number: GFG
Link: https://www.geeksforgeeks.org/longest-sub-array-sum-k/
Difficulty: Hard
Companies: Amazon, Google, Microsoft, Flipkart
Pattern: Prefix Sum + Hashing

Find the length of the longest subarray with sum equal to k.
Array can contain negative numbers.

Test Cases:
1. arr=[10,5,2,7,1,9], k=15   -> 4  ([5,2,7,1])
2. arr=[1,-1,5,-2,3], k=3     -> 4  ([1,-1,5,-2])
3. arr=[-1,2,3,-4,5], k=5     -> 5  (entire array)
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, compute sum, track max length with sum == k
# ============================================================
def longest_subarray_brute(arr, k):
    max_len = 0
    n = len(arr)
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += arr[j]
            if curr == k:
                max_len = max(max_len, j - i + 1)
    return max_len

# ============================================================
# BETTER — Two Pointers (only works for non-negative arrays)
# Time: O(n) | Space: O(1)
# Improvement: expand right, shrink left when sum > k.
# Fails with negatives because shrinking may miss valid subarrays.
# ============================================================
def longest_subarray_positive_only(arr, k):
    """Only correct when all elements >= 0."""
    left = curr = max_len = 0
    for right in range(len(arr)):
        curr += arr[right]
        while curr > k and left <= right:
            curr -= arr[left]
            left += 1
        if curr == k:
            max_len = max(max_len, right - left + 1)
    return max_len

# ============================================================
# OPTIMAL — Prefix Sum + HashMap
# Time: O(n) | Space: O(n)
# Improvement: store the FIRST occurrence of each prefix sum.
# If prefix[j] - prefix[i] = k, subarray [i+1..j] has sum k.
# To maximize length, we want the earliest i → store first_seen only.
# Works with negatives. Single pass.
# ============================================================
def longest_subarray_sum_k(arr, k):
    prefix_sum = 0
    max_len = 0
    first_seen = {0: -1}   # prefix_sum -> earliest index

    for i, num in enumerate(arr):
        prefix_sum += num

        if prefix_sum - k in first_seen:
            max_len = max(max_len, i - first_seen[prefix_sum - k])

        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = i   # Only store first occurrence

    return max_len


print(longest_subarray_sum_k([10, 5, 2, 7, 1, 9], 15))   # 4
print(longest_subarray_sum_k([1, -1, 5, -2, 3], 3))       # 4
print(longest_subarray_sum_k([-1, 2, 3, -4, 5], 5))       # 5
