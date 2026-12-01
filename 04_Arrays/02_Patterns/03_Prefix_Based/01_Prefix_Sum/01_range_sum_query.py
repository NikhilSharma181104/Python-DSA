"""
Range Sum Query - Immutable
LeetCode 303: https://leetcode.com/problems/range-sum-query-immutable/
Difficulty: Easy

Handle multiple range sum queries on immutable array.

Test Cases:
1. nums=[-2,0,3,-5,2,-1]: sumRange(0,2)->1, sumRange(2,5)->-1, sumRange(0,5)->-3
"""

# ============================================================
# BRUTE FORCE
# Time: O(n) per query | Space: O(1)
# Sum elements from left to right for every query
# ============================================================
class NumArrayBrute:
    def __init__(self, nums):
        self.nums = nums

    def sumRange(self, left, right):
        return sum(self.nums[left:right+1])   # O(n) each call

# ============================================================
# OPTIMAL — Prefix Sum
# Time: O(n) build, O(1) per query | Space: O(n)
# Improvement: precompute prefix[i] = sum of nums[0..i-1].
# Any range sum = prefix[right+1] - prefix[left]. Constant time per query.
# ============================================================
class NumArray:
    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)
        for i, num in enumerate(nums):
            self.prefix[i+1] = self.prefix[i] + num

    def sumRange(self, left, right):
        return self.prefix[right+1] - self.prefix[left]


na = NumArray([-2,0,3,-5,2,-1])
print(na.sumRange(0,2))   # 1
print(na.sumRange(2,5))   # -1
print(na.sumRange(0,5))   # -3
