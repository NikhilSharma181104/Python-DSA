"""
Moving Average from Data Stream
LeetCode 346 — https://leetcode.com/problems/moving-average-from-data-stream/

Last k numbers ka moving average return karo.

Input:  MovingAverage(3), next(1), next(10), next(3), next(5)
Output: 1.0, 5.5, 4.67, 6.0

Approach: maxlen deque + running sum
Time: O(1) per next(), Space: O(k)
"""

from collections import deque

class MovingAverage:
    """
    maxlen=k deque — automatically removes oldest when full.
    Running sum maintain karo taaki average O(1) ho.
    """
    def __init__(self, size: int):
        self.window = deque(maxlen=size)
        self.running_sum = 0

    def next(self, val: int) -> float:
        # Agar window full hai, oldest automatically remove hoga
        if len(self.window) == self.window.maxlen:
            self.running_sum -= self.window[0]   # subtract oldest
        self.window.append(val)
        self.running_sum += val
        return self.running_sum / len(self.window)

print("--- Moving Average from Stream ---")
ma = MovingAverage(3)
print(ma.next(1))    # 1.0
print(ma.next(10))   # 5.5
print(ma.next(3))    # 4.666...
print(ma.next(5))    # 6.0
