"""
Sort a Stack
Using one extra stack — classic interview problem.

Input:  stack = [5, 1, 4, 2, 3]  (top = 3)
Output: stack = [5, 4, 3, 2, 1]  (top = 1 — ascending bottom→top)

Equivalent to: smallest elements at top

Approach: Insertion sort style with extra stack
Time: O(n²), Space: O(n)
"""

# ============================================
# SORT USING EXTRA STACK
# ============================================

def sort_stack(stack):
    """
    Algorithm (like insertion sort):
      sorted_stack = []
      While input not empty:
        x = input.pop()
        While sorted_stack has elements BIGGER than x:
          Move them back to input  ← make room for x
        Push x to sorted_stack

    Result: sorted_stack has smallest at top

    Time: O(n²) — n elements, each can travel n times
    Space: O(n) — extra stack
    """
    sorted_stack = []

    while stack:
        x = stack.pop()   # current element to insert

        # Move elements bigger than x back to input
        while sorted_stack and sorted_stack[-1] > x:
            stack.append(sorted_stack.pop())

        sorted_stack.append(x)

    return sorted_stack


# ============================================
# TRACE
# ============================================

print("--- Sort Stack Trace: [5,1,4,2,3] ---")
stack = [5, 1, 4, 2, 3]
print(f"Input (bottom→top): {stack}, top={stack[-1]}")

sorted_stack = []
steps = 0
orig = list(stack)

while stack:
    x = stack.pop()
    moved = []
    while sorted_stack and sorted_stack[-1] > x:
        val = sorted_stack.pop()
        stack.append(val)
        moved.append(val)
    sorted_stack.append(x)
    steps += 1
    print(f"  step {steps}: insert {x:2}, moved_back={moved}, "
          f"input={stack}, sorted={sorted_stack}")

print(f"\n  Sorted (bottom→top): {sorted_stack}")
print(f"  Top = {sorted_stack[-1]} (smallest) ← correct for sort_asc")


# ============================================
# SORT ASCENDING vs DESCENDING
# ============================================

print("\n--- Sort Variations ---")

def sort_stack_asc(stack):
    """Smallest at top"""
    return sort_stack(stack)

def sort_stack_desc(stack):
    """Largest at top — reverse the condition"""
    sorted_stack = []
    while stack:
        x = stack.pop()
        while sorted_stack and sorted_stack[-1] < x:   # < instead of >
            stack.append(sorted_stack.pop())
        sorted_stack.append(x)
    return sorted_stack

stack = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Input:      {stack}")
print(f"Sort asc (small at top): {sort_stack_asc(list(stack))}")
print(f"Sort desc (large at top):{sort_stack_desc(list(stack))}")


# ============================================
# PYTHONIC SHORTCUT (for reference)
# ============================================

print("\n--- Pythonic Sort (O(n log n)) ---")

"""
Interview mein extra stack approach use karo.
Real code mein: simply sorted() use karo.
"""

stack = [5, 1, 4, 2, 3]
sorted_asc = sorted(stack)          # list, smallest first
sorted_desc = sorted(stack, reverse=True)  # largest first
print(f"sorted() asc:  {sorted_asc}")
print(f"sorted() desc: {sorted_desc}")

# As a stack (top = last element):
print(f"As stack (asc, smallest at top): {sorted_asc}  ← top={sorted_asc[-1]}")
print(f"As stack (desc, largest at top): {sorted_desc} ← top={sorted_desc[-1]}")
