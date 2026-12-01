"""
Implement Queue using Stacks
LeetCode 232 — https://leetcode.com/problems/implement-queue-using-stacks/

Two stacks se FIFO queue implement karo.
  push(x)  — O(1)
  pop()    — O(1) amortized
  peek()   — O(1) amortized
  empty()  — O(1)

Time: O(1) amortized all, Space: O(n)
"""

class MyQueue:
    def __init__(self):
        self.s1 = []   # input stack
        self.s2 = []   # output stack

    def push(self, x: int) -> None:
        self.s1.append(x)

    def _pour(self):
        """s2 empty ho to s1 se pour karo (amortized O(1))"""
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

    def pop(self) -> int:
        self._pour()
        return self.s2.pop()

    def peek(self) -> int:
        self._pour()
        return self.s2[-1]

    def empty(self) -> bool:
        return not self.s1 and not self.s2

print("--- Queue Using Stacks ---")
q = MyQueue()
q.push(1); q.push(2)
print("peek:", q.peek())   # 1
print("pop:", q.pop())     # 1
print("empty:", q.empty()) # False
q.push(3)
print("pop:", q.pop())     # 2
print("pop:", q.pop())     # 3
print("empty:", q.empty()) # True
