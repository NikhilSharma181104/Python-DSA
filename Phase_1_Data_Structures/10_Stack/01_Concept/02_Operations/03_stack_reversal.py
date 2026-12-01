"""
Reverse a Stack
Stack ko ulta karo — top neeche, bottom upar.

Input:  [1, 2, 3, 4, 5]  (bottom→top: 1 at bottom, 5 at top)
Output: [5, 4, 3, 2, 1]  (5 at bottom, 1 at top)

Three approaches:
1. Extra stack — O(n) time, O(n) space
2. Recursion  — O(n) time, O(n) call stack
3. Python slice — O(n) time, O(n) space (simplest)
"""

# ============================================
# APPROACH 1: EXTRA STACK
# ============================================

print("--- Approach 1: Extra Stack ---")

def reverse_stack_extra(stack):
    """
    Stack se pop karo → temp stack mein push karo.
    LIFO property se automatically reversed.

    Time: O(n), Space: O(n)
    """
    temp = []
    while stack:
        temp.append(stack.pop())
    return temp   # temp is now reversed

stack = [1, 2, 3, 4, 5]
print(f"Original:  {stack}  (top={stack[-1]})")
reversed_stack = reverse_stack_extra(list(stack))
print(f"Reversed:  {reversed_stack}  (top={reversed_stack[-1]})")


# ============================================
# APPROACH 2: RECURSION (in-place)
# ============================================

print("\n--- Approach 2: Recursion (In-Place) ---")

"""
Two helper functions:
  1. insert_at_bottom(stack, x): x ko stack ke bottom mein insert karo
  2. reverse(stack): top element uthao, baaki reverse karo, bottom mein daalo

Time: O(n²) — har element ke liye insert_at_bottom = O(n)
Space: O(n) — recursion call stack
"""

def insert_at_bottom(stack, x):
    """x ko stack ke bilkul neeche daalo."""
    if not stack:
        stack.append(x)
        return
    top = stack.pop()
    insert_at_bottom(stack, x)
    stack.append(top)

def reverse_stack_recursive(stack):
    """Top element uthao, baaki reverse karo, bottom mein daalo."""
    if len(stack) <= 1:
        return
    top = stack.pop()
    reverse_stack_recursive(stack)
    insert_at_bottom(stack, top)

stack = [1, 2, 3, 4, 5]
print(f"Original:  {stack}  (top={stack[-1]})")
reverse_stack_recursive(stack)
print(f"Reversed:  {stack}  (top={stack[-1]})")


# ============================================
# TRACE — RECURSION
# ============================================

print("\n--- Recursion Trace on [1, 2, 3] ---")
stack = [1, 2, 3]
print(f"Start: {stack}")

# Manual trace:
# reverse([1,2,3]): pop 3, reverse([1,2]), insert_at_bottom(3)
#   reverse([1,2]): pop 2, reverse([1]), insert_at_bottom(2)
#     reverse([1]): base case, return
#     insert_at_bottom([1], 2): pop 1, insert_at_bottom([],2)→[2], push 1 → [2,1]
#   Stack = [2,1], insert_at_bottom(3): pop 1, pop 2, insert_at_bottom([],3)→[3], push 2, push 1 → [3,2,1]
# Stack = [3,2,1]
print("After recursive reverse:", end=" ")
reverse_stack_recursive(stack)
print(stack)   # [3, 2, 1]


# ============================================
# APPROACH 3: PYTHONIC (simplest)
# ============================================

print("\n--- Approach 3: Python Reverse ---")

stack = [1, 2, 3, 4, 5]
print(f"Original: {stack}")
stack.reverse()            # in-place O(n), O(1) extra space
print(f"Reversed: {stack}")

# Or using slice
stack2 = [1, 2, 3, 4, 5]
reversed_view = stack2[::-1]
print(f"Via slice: {reversed_view} (new list, original unchanged: {stack2})")


# ============================================
# COMPARISON
# ============================================

print("\n--- Comparison ---")
"""
Approach        | Time  | Space | In-Place? | Notes
----------------|-------|-------|-----------|------------------------
Extra Stack     | O(n)  | O(n)  | No        | Simple, extra stack
Recursion       | O(n²) | O(n)  | Yes       | Elegant, call stack
Python reverse  | O(n)  | O(1)  | Yes       | Best for real code
"""
print("Interview: Extra Stack or Recursion (shows stack understanding)")
print("Real code: stack.reverse() or stack[::-1]")
