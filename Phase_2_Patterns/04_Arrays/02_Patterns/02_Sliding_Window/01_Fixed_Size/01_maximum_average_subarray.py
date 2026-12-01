"""
Maximum Average Subarray I
LeetCode 643: https://leetcode.com/problems/maximum-average-subarray-i/
Difficulty: Easy

Find contiguous subarray of length k with maximum average.

Test Cases:
1. nums=[1,12,-5,-6,50,3], k=4  -> 12.75
2. nums=[5], k=1                -> 5.0
3. nums=[0,4,0,3,2], k=1        -> 4.0
"""

# ============================================================
# BRUTE FORCE
# Time: O(n*k) | Space: O(1)
# Check every window of size k by summing k elements each time
# ============================================================
def find_max_average_brute(nums, k):
    max_avg = float('-inf')
    for i in range(len(nums) - k + 1):
        window_sum = sum(nums[i:i+k])   # O(k) sum each time
        max_avg = max(max_avg, window_sum / k)
    return max_avg

# ============================================================
# OPTIMAL — Sliding Window
# Time: O(n) | Space: O(1)
# Improvement: instead of recomputing sum from scratch each window,
# slide by adding the new right element and removing the old left element.
# Eliminates the inner O(k) loop → O(n) total.
# ============================================================
def find_max_average(nums, k):
    window_sum = sum(nums[:k])   # First window O(k) — done once
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]   # Slide: +right, -left
        max_sum = max(max_sum, window_sum)

    return max_sum / k


print(find_max_average([1,12,-5,-6,50,3], 4))  # 12.75
print(find_max_average([5], 1))                 # 5.0
print(find_max_average([0,4,0,3,2], 1))         # 4.0
