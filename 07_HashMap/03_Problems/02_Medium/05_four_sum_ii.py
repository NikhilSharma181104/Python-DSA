"""
4Sum II
LeetCode 454 — https://leetcode.com/problems/4sum-ii/

Input: A=[1,2], B=[-2,-1], C=[-1,2], D=[0,2]
Output: 2
"""

from collections import defaultdict

def four_sum_count(A, B, C, D):
    """Split into two halves — O(n²)"""
    ab_sums = defaultdict(int)
    for a in A:
        for b in B:
            ab_sums[a + b] += 1
    count = 0
    for c in C:
        for d in D:
            count += ab_sums[-(c + d)]
    return count

print("--- 4Sum II ---")
print(four_sum_count([1, 2], [-2, -1], [-1, 2], [0, 2]))  # 2
print(four_sum_count([0], [0], [0], [0]))                  # 1
