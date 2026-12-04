"""
Majority Element
LeetCode 169 — https://leetcode.com/problems/majority-element/

Input: nums = [3,2,3]
Output: 3
"""

from collections import Counter

def majority_element(nums):
    freq = Counter(nums)
    return max(freq, key=freq.get)

print("--- Majority Element ---")
print(majority_element([3, 2, 3]))          # 3
print(majority_element([2, 2, 1, 1, 1, 2, 2]))  # 2
