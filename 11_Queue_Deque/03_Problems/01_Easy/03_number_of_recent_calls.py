"""
Number of Recent Calls
LeetCode 933 — https://leetcode.com/problems/number-of-recent-calls/

Input:  ping(1), ping(100), ping(3001), ping(3002)
Output: 1, 2, 3, 3
"""

from collections import deque

class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)

print("--- Number of Recent Calls ---")
rc = RecentCounter()
print(rc.ping(1))     # 1
print(rc.ping(100))   # 2
print(rc.ping(3001))  # 3
print(rc.ping(3002))  # 3
