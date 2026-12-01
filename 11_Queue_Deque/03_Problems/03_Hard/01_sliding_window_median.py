"""
Sliding Window Median
LeetCode 480 — https://leetcode.com/problems/sliding-window-median/

Har window of size k ka median dhundo.

Input:  nums=[1,3,-1,-3,5,3,6,7], k=3
Output: [1,-1,-1,3,5,6]

Approach: Two Heaps (max-heap left half, min-heap right half)
  - left_max: smaller half (Python: negate for max-heap)
  - right_min: larger half (min-heap)
  - Balance: len(left) == len(right) or len(left) == len(right)+1
  - Median: left[0] if odd k else (left[0]+right[0])/2

Time: O(n*k) with lazy deletion, Space: O(k)
"""

import heapq
from collections import defaultdict

def median_sliding_window(nums, k):
    """
    Two heaps + lazy deletion (delayed removal using a dict).

    Add new element:
      1. Push to left_max (negate)
      2. Rebalance
    Remove old element:
      1. Mark in to_remove dict
      2. Lazy-clean heap tops

    Time: O(n log k), Space: O(k)
    """
    left_max = []   # max-heap (negated values) — smaller half
    right_min = []  # min-heap — larger half
    to_remove = defaultdict(int)  # lazy deletion tracker
    result = []

    def push(val):
        if not left_max or val <= -left_max[0]:
            heapq.heappush(left_max, -val)
        else:
            heapq.heappush(right_min, val)

    def balance():
        # left should be equal or 1 more than right
        while len(left_max) > len(right_min) + 1:
            heapq.heappush(right_min, -heapq.heappop(left_max))
        while len(right_min) > len(left_max):
            heapq.heappush(left_max, -heapq.heappop(right_min))

    def prune(heap, sign):
        # Remove marked elements from heap top
        while heap and to_remove[-sign * heap[0]] > 0:
            to_remove[-sign * heap[0]] -= 1
            heapq.heappop(heap)

    def get_median():
        if k % 2 == 1:
            return float(-left_max[0])
        return (-left_max[0] + right_min[0]) / 2.0

    # Initialize first window
    for i in range(k):
        push(nums[i])
    balance()
    result.append(get_median())

    # Slide window
    for i in range(k, len(nums)):
        # Add new element
        push(nums[i])

        # Mark old element for removal
        old = nums[i - k]
        to_remove[old] += 1

        # Lazy prune tops
        prune(left_max, -1)
        prune(right_min, 1)

        balance()

        # Lazy prune again after balance
        prune(left_max, -1)
        prune(right_min, 1)

        result.append(get_median())

    return result

print("--- Sliding Window Median ---")
print(median_sliding_window([1,3,-1,-3,5,3,6,7], 3))  # [1.0,-1.0,-1.0,3.0,5.0,6.0]
print(median_sliding_window([1,2,3,4,2,3,1,4,2], 3))  # [2.0,3.0,3.0,3.0,2.0,3.0,2.0]
