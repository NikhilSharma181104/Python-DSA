"""
Sliding Window Maximum
LeetCode 239 — https://leetcode.com/problems/sliding-window-maximum/

Input:  nums=[1,3,-1,-3,5,3,6,7], k=3
Output: [3,3,5,5,6,7]

Approach: Monotonic Decreasing Deque
Time: O(n), Space: O(k)
"""

from collections import deque

def max_sliding_window(nums, k):
    """
    dq mein indices store karo (front = index of current window max).
    Har element:
      1. Out-of-window front pop karo
      2. Smaller rear elements pop karo
      3. Current index push
      4. If window ready, append result
    """
    dq = deque()
    result = []
    for i in range(len(nums)):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result

print("--- Sliding Window Maximum ---")
print(max_sliding_window([1,3,-1,-3,5,3,6,7], 3))  # [3,3,5,5,6,7]
print(max_sliding_window([1], 1))                    # [1]
print(max_sliding_window([1,-1], 1))                 # [1,-1]
