"""
Sliding Window Maximum
LeetCode 239: https://leetcode.com/problems/sliding-window-maximum/
Difficulty: Hard

Return max of every window of size k.

Test Cases:
1. nums=[1,3,-1,-3,5,3,6,7], k=3  -> [3,3,5,5,6,7]
2. nums=[1], k=1                   -> [1]
3. nums=[1,3,1,2,0,5], k=3        -> [3,3,2,5]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n*k) | Space: O(1)
# For each window position, scan all k elements to find max
# ============================================================
def max_sliding_window_brute(nums, k):
    result = []
    for i in range(len(nums) - k + 1):
        result.append(max(nums[i:i+k]))   # O(k) max each time
    return result

# ============================================================
# BETTER — Max Heap
# Time: O(n log k) | Space: O(k)
# Improvement: use a max-heap to avoid full rescan.
# Push (value, index); lazily remove stale entries from top.
# ============================================================
import heapq

def max_sliding_window_heap(nums, k):
    heap = []   # max-heap via negation
    result = []
    for i in range(len(nums)):
        heapq.heappush(heap, (-nums[i], i))
        # Remove elements outside the window
        while heap[0][1] < i - k + 1:
            heapq.heappop(heap)
        if i >= k - 1:
            result.append(-heap[0][0])
    return result

# ============================================================
# OPTIMAL — Monotonic Deque
# Time: O(n) | Space: O(k)
# Improvement: deque stores indices in decreasing order of value.
# Front is always the max of the current window.
# Each element is pushed and popped at most once → O(n) total.
# ============================================================
from collections import deque

def max_sliding_window(nums, k):
    dq = deque()    # Indices, front = index of current window max
    result = []

    for i in range(len(nums)):
        # Remove indices outside current window
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Remove indices whose values are smaller than nums[i]
        # (they can never be max while nums[i] is in the window)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


print(max_sliding_window([1,3,-1,-3,5,3,6,7], 3))  # [3,3,5,5,6,7]
print(max_sliding_window([1], 1))                    # [1]
print(max_sliding_window([1,3,1,2,0,5], 3))          # [3,3,2,5]
