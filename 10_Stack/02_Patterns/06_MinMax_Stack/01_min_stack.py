"""
Min Stack
LeetCode 155 — https://leetcode.com/problems/min-stack/

Design a stack that supports push, pop, top, and getMin in O(1).

Input:
  MinStack()
  push(-2), push(0), push(-3)
  getMin() → -3
  pop()
  top()    → 0
  getMin() → -2

Approach: Auxiliary min_stack — tracks current minimum at every level.

Time: O(1) all operations
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

class MinStack:
    """
    Two stacks:
      stack     → main stack (all values)
      min_stack → current minimum at each level

    Visualization:
      push(5): stack=[5],     min_stack=[5]
      push(2): stack=[5,2],   min_stack=[5,2]   ← 2 is new min
      push(8): stack=[5,2,8], min_stack=[5,2,2] ← min still 2
      push(1): stack=[5,2,8,1], min_stack=[5,2,2,1]

      getMin() → min_stack[-1] = 1   ✅ O(1)
      pop()    → stack=[5,2,8], min_stack=[5,2,2]
      getMin() → 2   ✅ O(1) again
    """

    def __init__(self):
        self.stack = []
        self.min_stack = []   # min_stack[-1] = current minimum

    def push(self, val):
        """
        Push val onto main stack.
        min_stack mein min(val, current_min) push karo.
        Time: O(1)
        """
        self.stack.append(val)
        curr_min = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(curr_min)

    def pop(self):
        """
        Dono stacks se saath pop karo.
        Time: O(1)
        """
        if not self.stack:
            raise IndexError("pop from empty stack")
        self.min_stack.pop()
        return self.stack.pop()

    def top(self):
        """Top element (without removing). Time: O(1)"""
        if not self.stack:
            raise IndexError("top of empty stack")
        return self.stack[-1]

    def getMin(self):
        """Current minimum in O(1). Time: O(1)"""
        if not self.min_stack:
            raise IndexError("getMin on empty stack")
        return self.min_stack[-1]


# ============================================
# TRACE
# ============================================

print("--- Trace ---")
ms = MinStack()
operations = [(-2, "push"), (0, "push"), (-3, "push"),
              (None, "getMin"), (None, "pop"),
              (None, "top"), (None, "getMin")]

for val, op in operations:
    if op == "push":
        ms.push(val)
        print(f"  push({val:2}) → stack={ms.stack}, min_stack={ms.min_stack}")
    elif op == "pop":
        ms.pop()
        print(f"  pop()    → stack={ms.stack}, min_stack={ms.min_stack}")
    elif op == "top":
        print(f"  top()    → {ms.top()}")
    elif op == "getMin":
        print(f"  getMin() → {ms.getMin()}")


# ============================================
# TESTS
# ============================================

print("\n--- Min Stack ---")
s = MinStack()
s.push(-2)
s.push(0)
s.push(-3)
print("getMin:", s.getMin())   # -3
s.pop()
print("top:", s.top())         # 0
print("getMin:", s.getMin())   # -2

print("\n--- Min Stack: push in various orders ---")
s2 = MinStack()
for v in [3, 5, 1, 4, 2]:
    s2.push(v)
    print(f"  push({v}) → min={s2.getMin()}")
