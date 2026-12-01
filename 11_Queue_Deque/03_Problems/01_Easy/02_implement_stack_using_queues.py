"""
Implement Stack using Queues
LeetCode 225 — https://leetcode.com/problems/implement-stack-using-queues/

One queue se LIFO stack implement karo.
  push(x) — O(n): naya element queue mein add karo phir rotate
  pop()   — O(1): front se nikalo
  top()   — O(1)
  empty() — O(1)

Approach: push ke time pe queue rotate karo so new element becomes front.
"""

from collections import deque

class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        """O(n): x ko front pe laane ke liye rotate karo"""
        self.q.append(x)
        # Rotate: x ke pehle ke saare elements rear pe bhejo
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())
        # Ab x front pe hai

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return len(self.q) == 0

print("--- Stack Using Queues ---")
s = MyStack()
s.push(1); s.push(2); s.push(3)
print("top:", s.top())    # 3
print("pop:", s.pop())    # 3
print("top:", s.top())    # 2
print("empty:", s.empty())# False
