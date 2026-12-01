"""
Design Hit Counter
LeetCode 362 — https://leetcode.com/problems/design-hit-counter/

HitCounter:
  hit(timestamp)          → record a hit at this time
  getHits(timestamp)      → return hits in last 300 seconds [t-299, t]

Approach: deque — remove old hits, return size
Time: O(1) amortized, Space: O(n)
"""

from collections import deque

class HitCounter:
    def __init__(self):
        self.hits = deque()   # stores timestamps

    def hit(self, timestamp: int) -> None:
        self.hits.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        # 300 se zyada purane hits remove karo
        while self.hits and self.hits[0] <= timestamp - 300:
            self.hits.popleft()
        return len(self.hits)

print("--- Design Hit Counter ---")
hc = HitCounter()
hc.hit(1); hc.hit(2); hc.hit(3)
print(hc.getHits(4))    # 3
hc.hit(300)
print(hc.getHits(300))  # 4
print(hc.getHits(301))  # 3 (hit at t=1 is out of window [2,301])
