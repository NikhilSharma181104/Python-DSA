"""
Problem: Longest Bitonic Subsequence
Number: GFG (DP-15)
Link: https://www.geeksforgeeks.org/longest-bitonic-subsequence-dp-15/
Difficulty: Medium
Companies: Amazon, Flipkart, Paytm
Pattern: Dynamic Programming (LIS variant)

Find the length of the longest subsequence that first increases then decreases.
A purely increasing or purely decreasing sequence also counts.

Test Cases:
1. [1,11,2,10,4,5,2,1]  -> 6  ([1,2,10,4,2,1])
2. [12,11,40,5,3,1]     -> 5  ([12,11,5,3,1])
3. [1,2,3,4,5]          -> 5  (purely increasing)
"""

# ============================================================
# BRUTE FORCE — Generate All Subsequences
# Time: O(2^n * n) | Space: O(n)
# Generate every subsequence, check if it's bitonic, track max length
# ============================================================
def is_bitonic(seq):
    if len(seq) <= 1:
        return True
    i = 0
    while i < len(seq) - 1 and seq[i] < seq[i+1]:
        i += 1
    while i < len(seq) - 1 and seq[i] > seq[i+1]:
        i += 1
    return i == len(seq) - 1

def lis_bitonic_brute(arr):
    n = len(arr)
    max_len = 1
    for mask in range(1, 1 << n):
        subseq = [arr[i] for i in range(n) if mask & (1 << i)]
        if is_bitonic(subseq):
            max_len = max(max_len, len(subseq))
    return max_len

# ============================================================
# OPTIMAL — DP: LIS from Left + LDS from Right
# Time: O(n²) | Space: O(n)
# Improvement: compute LIS ending at each index (left pass) and
# LDS starting at each index (right pass = LIS from right).
# Bitonic length at peak i = lis[i] + lds[i] - 1.
# No need to enumerate subsequences — O(n²) DP.
# ============================================================
def longest_bitonic(arr):
    n = len(arr)

    # LIS ending at each index
    lis = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                lis[i] = max(lis[i], lis[j] + 1)

    # LDS starting at each index (= LIS from right)
    lds = [1] * n
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                lds[i] = max(lds[i], lds[j] + 1)

    return max(lis[i] + lds[i] - 1 for i in range(n))


print(longest_bitonic([1,11,2,10,4,5,2,1]))  # 6
print(longest_bitonic([12,11,40,5,3,1]))      # 5
print(longest_bitonic([1,2,3,4,5]))           # 5
