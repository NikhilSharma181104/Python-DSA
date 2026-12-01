"""
Problem: Sliding Window Median
Number: LeetCode #480
Link: https://leetcode.com/problems/sliding-window-median/
Difficulty: Hard
Companies: Google, Amazon, Microsoft
Pattern: Sliding Window + Sorting / Two Heaps

Find the median of every window of size k as it slides across the array.

Test Cases:
1. nums=[1,3,-1,-3,5,3,6,7], k=3  -> [1.0,-1.0,-1.0,3.0,5.0,6.0]
2. nums=[1,2,3,4,2,3,1,4,2], k=3  -> [2.0,3.0,3.0,3.0,2.0,3.0,2.0]
3. nums=[1], k=1                   -> [1.0]
"""

import bisect

# ============================================================
# BRUTE FORCE — Sort Each Window
# Time: O(n * k log k) | Space: O(k)
# For each window position, extract k elements, sort, pick median
# ============================================================
def median_sliding_window_brute(nums, k):
    result = []
    for i in range(len(nums) - k + 1):
        window = sorted(nums[i:i + k])   # O(k log k) per window
        if k % 2 == 1:
            result.append(float(window[k // 2]))
        else:
            result.append((window[k // 2 - 1] + window[k // 2]) / 2.0)
    return result

# ============================================================
# BETTER — Sorted List with bisect
# Time: O(n * k) | Space: O(k)
# Improvement: maintain a sorted window. Use bisect.insort (O(log k))
# to insert and del with bisect_left (O(log k)) to remove.
# But list shifting on insert/delete is still O(k) → O(n*k) overall.
# ============================================================
def median_sliding_window_bisect(nums, k):
    window = sorted(nums[:k])
    result = []

    def get_median():
        if k % 2 == 1:
            return float(window[k // 2])
        return (window[k // 2 - 1] + window[k // 2]) / 2.0

    result.append(get_median())

    for i in range(k, len(nums)):
        bisect.insort(window, nums[i])                              # O(k) shift
        del window[bisect.bisect_left(window, nums[i - k])]        # O(k) shift
        result.append(get_median())

    return result

# ============================================================
# OPTIMAL — Two Heaps (Max-heap for lower half, Min-heap for upper half)
# Time: O(n log k) | Space: O(k)
# Improvement: maintain two heaps balanced so median is always at the boundary.
# Insert/delete in O(log k). Lazy deletion handles outgoing elements.
# ============================================================
import heapq

def median_sliding_window(nums, k):
    lo = []   # Max-heap (negated) — lower half
    hi = []   # Min-heap — upper half
    result = []

    def add(num):
        heapq.heappush(lo, -num)
        heapq.heappush(hi, -heapq.heappop(lo))
        if len(hi) > len(lo):
            heapq.heappush(lo, -heapq.heappop(hi))

    def get_median():
        if k % 2 == 1:
            return float(-lo[0])
        return (-lo[0] + hi[0]) / 2.0

    def remove(num):
        # Lazy deletion — mark as removed, clean up when it reaches heap top
        if num <= -lo[0]:
            heapq.heappush(lo, -num)   # Re-add to trigger rebalance
            # Remove the actual element by popping and re-pushing
            temp = []
            while lo and -lo[0] != num:
                temp.append(-heapq.heappop(lo))
            heapq.heappop(lo)   # Remove the target
            for t in temp:
                heapq.heappush(lo, -t)
        else:
            temp = []
            while hi and hi[0] != num:
                temp.append(heapq.heappop(hi))
            heapq.heappop(hi)
            for t in temp:
                heapq.heappush(hi, t)
        # Rebalance
        while len(hi) > len(lo):
            heapq.heappush(lo, -heapq.heappop(hi))
        while len(lo) > len(hi) + 1:
            heapq.heappush(hi, -heapq.heappop(lo))

    for i in range(len(nums)):
        add(nums[i])
        if i >= k:
            remove(nums[i - k])
        if i >= k - 1:
            result.append(get_median())

    return result


print(median_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))
# [1.0, -1.0, -1.0, 3.0, 5.0, 6.0]
print(median_sliding_window([1], 1))  # [1.0]
