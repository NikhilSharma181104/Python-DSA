"""
Minimum Size Subarray Sum
LeetCode 209: https://leetcode.com/problems/minimum-size-subarray-sum/
Difficulty: Medium

Find minimum length subarray with sum >= target.

Test Cases:
1. target=7, nums=[2,3,1,2,4,3]  -> 2
2. target=4, nums=[1,4,4]         -> 1
3. target=11, nums=[1,1,1,1,1]   -> 0
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every possible subarray, track minimum length with sum >= target
# ============================================================
def min_sub_array_len_brute(target, nums):
    n = len(nums)
    min_len = float('inf')
    for i in range(n):
        curr_sum = 0
        for j in range(i, n):
            curr_sum += nums[j]
            if curr_sum >= target:
                min_len = min(min_len, j - i + 1)
                break   # No need to extend further — already found shortest from i
    return min_len if min_len != float('inf') else 0

# ============================================================
# BETTER — Prefix Sum + Binary Search
# Time: O(n log n) | Space: O(n)
# Improvement: build prefix sums, then for each start i binary search
# for the smallest j where prefix[j] - prefix[i] >= target.
# ============================================================
import bisect

def min_sub_array_len_prefix(target, nums):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + nums[i]

    min_len = float('inf')
    for i in range(n):
        needed = prefix[i] + target
        j = bisect.bisect_left(prefix, needed)
        if j <= n:
            min_len = min(min_len, j - i)
    return min_len if min_len != float('inf') else 0

# ============================================================
# OPTIMAL — Sliding Window (Expand + Shrink)
# Time: O(n) | Space: O(1)
# Improvement: two pointers — expand right to grow sum, shrink left
# once sum >= target. Each element is added/removed at most once.
# ============================================================
def min_sub_array_len(target, nums):
    left = 0
    curr_sum = 0
    min_len = float('inf')

    for right in range(len(nums)):
        curr_sum += nums[right]

        while curr_sum >= target:           # Valid window — try to shrink
            min_len = min(min_len, right - left + 1)
            curr_sum -= nums[left]
            left += 1

    return min_len if min_len != float('inf') else 0


print(min_sub_array_len(7, [2,3,1,2,4,3]))  # 2
print(min_sub_array_len(4, [1,4,4]))         # 1
print(min_sub_array_len(11, [1,1,1,1,1]))    # 0
