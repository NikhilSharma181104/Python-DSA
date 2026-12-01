"""
Number of Recent Calls — Sliding Time Window
LeetCode 933 — https://leetcode.com/problems/number-of-recent-calls/

RecentCounter class:
  ping(t): Request at time t. Return count of requests in [t-3000, t].

Input:  ping(1), ping(100), ping(3001), ping(3002)
Output: 1, 2, 3, 3

Approach: deque — old requests (< t-3000) ko popleft karo.

Time: O(1) amortized per ping
Space: O(n) — at most 3000 requests in window
"""

from collections import deque

# ============================================
# SOLUTION
# ============================================

class RecentCounter:
    """
    deque mein timestamps store karo.
    Har ping pe:
      1. Append t
      2. Pop left jab tak front < t - 3000
      3. Return deque size

    Time: O(1) amortized
    Space: O(3000) ≈ O(1) practically
    """

    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        # Window se bahar ke requests remove karo
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)


# ============================================
# TRACE
# ============================================

print("--- Recent Counter Trace ---")
rc = RecentCounter()
pings = [1, 100, 3001, 3002]
for t in pings:
    count = rc.ping(t)
    print(f"  ping({t:4}) → window=[{max(1, t-3000)},{t}], count={count}, queue={list(rc.q)}")


# ============================================
# TESTS
# ============================================

print("\n--- Tests ---")
rc2 = RecentCounter()
print(rc2.ping(1))     # 1
print(rc2.ping(100))   # 2
print(rc2.ping(3001))  # 3
print(rc2.ping(3002))  # 3  (ping(1) is out of [2, 3002])
