"""
Implement Queue Using Stacks
LeetCode 232 — https://leetcode.com/problems/implement-queue-using-stacks/

FIFO queue ko sirf two stacks se implement karo.

MyQueue():
  push(x)  — add to back
  pop()    — remove from front
  peek()   — front element
  empty()  — is queue empty?

Approach: Two stacks (s1=input, s2=output)
  push → always to s1
  pop/peek → s2 se (empty ho to s1 → s2 pour)

Time: O(1) amortized for all ops
Space: O(n)
"""

class MyQueue:
    def __init__(self):
        self.s1 = []   # input stack
        self.s2 = []   # output stack

    def push(self, x):
        """Always push to s1. O(1)"""
        self.s1.append(x)

    def _pour(self):
        """s2 empty ho to s1 se pour karo. Amortized O(1)"""
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

    def pop(self):
        """Front se remove karo. Amortized O(1)"""
        self._pour()
        return self.s2.pop()

    def peek(self):
        """Front element dekho. Amortized O(1)"""
        self._pour()
        return self.s2[-1]

    def empty(self):
        return not self.s1 and not self.s2


print("--- Implement Queue Using Stacks ---")
q = MyQueue()
q.push(1)
q.push(2)
print("peek:", q.peek())    # 1  (FIFO — first in)
print("pop:", q.pop())      # 1
print("empty:", q.empty())  # False
q.push(3)
print("pop:", q.pop())      # 2
print("pop:", q.pop())      # 3
print("empty:", q.empty())  # True
