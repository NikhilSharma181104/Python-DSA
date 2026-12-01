"""
Problem: Maximum Gap
Number: LeetCode #164
Link: https://leetcode.com/problems/maximum-gap/
Difficulty: Hard
Companies: Amazon, Google
Pattern: Bucket Sort / Pigeonhole Principle

Find the maximum difference between successive elements in sorted form.
Must be O(n) time and space.

Test Cases:
1. [3,6,9,1]     -> 3
2. [10]          -> 0
3. [1,10000000]  -> 9999999
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Sort with comparison sort, then scan adjacent differences
# ============================================================
def maximum_gap_brute(nums):
    if len(nums) < 2:
        return 0
    nums_sorted = sorted(nums)   # O(n log n) comparison sort
    return max(nums_sorted[i+1] - nums_sorted[i] for i in range(len(nums_sorted)-1))

# ============================================================
# BETTER — Comparison Sort + Scan
# Time: O(n log n) | Space: O(1)
# Improvement: sort then single pass for max gap. Clean but still O(n log n).
# ============================================================
def maximum_gap_sort(nums):
    if len(nums) < 2:
        return 0
    nums.sort()
    max_gap = 0
    for i in range(1, len(nums)):
        max_gap = max(max_gap, nums[i] - nums[i-1])
    return max_gap

# ============================================================
# OPTIMAL — Bucket Sort (Pigeonhole Principle)
# Time: O(n) | Space: O(n)
# Improvement: by pigeonhole, the max gap must span at least one empty bucket
# when n numbers are placed into n-1 equal-width buckets.
# So we only need min/max per bucket — no sorting within buckets.
# Max gap = max(next_bucket_min - prev_bucket_max) across non-empty buckets.
# ============================================================
def maximum_gap(nums):
    if len(nums) < 2:
        return 0

    n = len(nums)
    min_val, max_val = min(nums), max(nums)

    if min_val == max_val:
        return 0

    bucket_size  = max(1, (max_val - min_val) // (n - 1))
    bucket_count = (max_val - min_val) // bucket_size + 1
    buckets = [[float('inf'), float('-inf')] for _ in range(bucket_count)]

    for num in nums:
        idx = (num - min_val) // bucket_size
        buckets[idx][0] = min(buckets[idx][0], num)
        buckets[idx][1] = max(buckets[idx][1], num)

    max_gap = 0
    prev_max = min_val
    for b_min, b_max in buckets:
        if b_min == float('inf'):
            continue   # Empty bucket — gap crosses here
        max_gap = max(max_gap, b_min - prev_max)
        prev_max = b_max

    return max_gap


print(maximum_gap([3,6,9,1]))    # 3
print(maximum_gap([10]))          # 0
print(maximum_gap([1,10000000])) # 9999999
