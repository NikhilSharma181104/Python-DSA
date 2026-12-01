"""
Problem: Minimum Window Subarray (containing all target elements)
Number: LeetCode #76 (string), adapted for arrays
Link: https://leetcode.com/problems/minimum-window-substring/
Difficulty: Hard
Companies: Amazon, Google, Facebook, Microsoft, Apple
Pattern: Sliding Window + Hashing

Find the minimum length subarray of nums that contains all elements of target.

Test Cases:
1. nums=[1,2,3,1,4,2], target=[1,2]  -> [1,2] (length 2)
2. nums=[1,2,3,4,5],   target=[1,5]  -> [1,2,3,4,5] (length 5)
3. nums=[1,1,1,1],     target=[1,1]  -> [1,1] (length 2)
"""

from collections import Counter

# ============================================================
# BRUTE FORCE
# Time: O(n² * t) | Space: O(t)
# Try every subarray, check if it contains all target elements
# ============================================================
def min_window_brute(nums, target):
    need = Counter(target)
    min_len = float('inf')
    result = []
    n = len(nums)
    for i in range(n):
        have = {}
        for j in range(i, n):
            have[nums[j]] = have.get(nums[j], 0) + 1
            # Check if all target elements are satisfied
            if all(have.get(k, 0) >= v for k, v in need.items()):
                if j - i + 1 < min_len:
                    min_len = j - i + 1
                    result = nums[i:j+1]
                break   # No need to extend — already found shortest from i
    return result

# ============================================================
# BETTER — Sliding Window without formed counter
# Time: O(n * t) | Space: O(t)
# Improvement: use sliding window but check all target keys each shrink step.
# Better than brute but still O(t) check per shrink.
# ============================================================
def min_window_simple(nums, target):
    need = Counter(target)
    have = {}
    left = 0
    min_len = float('inf')
    result = []

    for right in range(len(nums)):
        have[nums[right]] = have.get(nums[right], 0) + 1

        while all(have.get(k, 0) >= v for k, v in need.items()):
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = nums[left:right+1]
            have[nums[left]] -= 1
            left += 1

    return result

# ============================================================
# OPTIMAL — Sliding Window + formed counter
# Time: O(n) | Space: O(t)
# Improvement: track a `formed` counter — incremented only when a target
# element's count in window exactly meets the required count.
# Avoids checking all target keys on every shrink step → O(1) per step.
# ============================================================
def min_window_subarray(nums, target):
    need = Counter(target)
    have = {}
    formed = 0
    required = len(need)
    left = 0
    min_len = float('inf')
    result = []

    for right in range(len(nums)):
        num = nums[right]
        have[num] = have.get(num, 0) + 1
        if num in need and have[num] == need[num]:
            formed += 1

        while formed == required:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = nums[left:right+1]
            left_num = nums[left]
            have[left_num] -= 1
            if left_num in need and have[left_num] < need[left_num]:
                formed -= 1
            left += 1

    return result


print(min_window_subarray([1, 2, 3, 1, 4, 2], [1, 2]))  # [1, 2]
print(min_window_subarray([1, 2, 3, 4, 5], [1, 5]))      # [1, 2, 3, 4, 5]
print(min_window_subarray([1, 1, 1, 1], [1, 1]))          # [1, 1]
