"""
Stack — What is it?
LIFO concept, Python list as stack, real-world analogy

Time: O(1) push, pop, peek
Space: O(n)
"""

# ============================================
# WHAT IS A STACK?
# ============================================

"""
Stack = LIFO — Last In, First Out

Real-world analogies:
  📚 Stack of books    — upar wali kitaab pehle uthti hai
  🍽️ Stack of plates   — upar wali plate pehle milti hai
  ↩️ Browser back btn  — last visited page pehle milti hai
  ↶  Undo (Ctrl+Z)     — last action pehle undo hoti hai

Push sequence: 1 → 2 → 3 → 4 → 5

  After push(1):    After push(2):    After push(3):
    ┌───┐             ┌───┐             ┌───┐
    │ 1 │← top        │ 2 │← top        │ 3 │← top
    └───┘             │ 1 │             │ 2 │
                      └───┘             │ 1 │
                                        └───┘

  pop() → returns 3  (LIFO — last in, first out)

    ┌───┐
    │ 2 │← top
    │ 1 │
    └───┘
"""


# ============================================
# PYTHON LIST AS STACK
# ============================================

print("--- Python List as Stack ---")

"""
Python list stack ke liye perfect hai:
  append() → push  — O(1) amortized
  pop()    → pop   — O(1)
  [-1]     → peek  — O(1)
  len()    → size  — O(1)
"""

stack = []

# PUSH
stack.append(10)
stack.append(20)
stack.append(30)
print("After push 10,20,30:", stack)    # [10, 20, 30]

# PEEK — top element (without removing)
print("Peek (top):", stack[-1])         # 30

# POP — remove and return top
val = stack.pop()
print("Pop:", val)                      # 30
print("After pop:", stack)             # [10, 20]

# SIZE
print("Size:", len(stack))             # 2

# IS EMPTY
print("Is empty:", not stack)          # False
stack_empty = []
print("Empty stack:", not stack_empty) # True


# ============================================
# PUSH AND POP SEQUENCE TRACE
# ============================================

print("\n--- Push/Pop Trace ---")

stack = []
operations = [
    ("push", 5), ("push", 10), ("push", 15),
    ("pop", None), ("push", 20), ("pop", None), ("pop", None)
]

for op, val in operations:
    if op == "push":
        stack.append(val)
        print(f"  push({val:2}) → stack = {stack}")
    else:
        popped = stack.pop()
        print(f"  pop()      → {popped}, stack = {stack}")


# ============================================
# STACK — KEY PROPERTIES
# ============================================

print("\n--- Stack Properties ---")

"""
1. Only top access — middle elements directly access nahi ho sakte
2. LIFO order — last pushed, first popped
3. O(1) all operations — constant time
4. Used for: DFS, recursion simulation, expression parsing, undo
"""

# Demonstrate: can only access TOP, not middle
stack = [1, 2, 3, 4, 5]
print("Stack:", stack)
print("Top (peek):", stack[-1])     # 5 — can see top

# To access 3 (middle), you MUST pop 5 and 4 first
# This is the key constraint of a stack

print("\nTo access 3, we must pop 5 and 4:")
while stack[-1] != 3:
    print(f"  pop → {stack.pop()}, remaining: {stack}")
print(f"  Now top is: {stack[-1]}")


# ============================================
# COMMON STACK PATTERNS (preview)
# ============================================

print("\n--- Common Use Cases ---")

# 1. Reverse a sequence using stack
print("1. Reverse using stack:")
items = [1, 2, 3, 4, 5]
temp = []
for x in items:
    temp.append(x)          # push
stack = []
while temp:
    stack.append(temp.pop())  # pop
print("   Original:", items)
print("   Reversed:", stack)   # [5, 4, 3, 2, 1]


# 2. Balanced parentheses check
print("\n2. Balanced parentheses:")

def is_balanced(s):
    stack = []
    mapping = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
    return not stack

print("   '(())':", is_balanced("(())"))    # True
print("   '([{}])':", is_balanced("([{}])"))# True
print("   '([)]':", is_balanced("([)]"))    # False
print("   '(((':", is_balanced("((("))      # False


# 3. Simulate recursion using stack
print("\n3. Factorial using stack (simulate recursion):")

def factorial_stack(n):
    stack = []
    for i in range(1, n + 1):
        stack.append(i)
    result = 1
    while stack:
        result *= stack.pop()
    return result

print("   5! =", factorial_stack(5))   # 120


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Stack:
  - LIFO — Last In, First Out
  - O(1) push, pop, peek
  - Python mein: list.append() = push, list.pop() = pop
  - Top ke alawa koi direct access nahi

When to use:
  - Reverse karna ho
  - Balanced brackets check
  - Undo/redo operations
  - DFS traversal
  - Expression evaluation
  - Next greater/smaller element problems
"""
