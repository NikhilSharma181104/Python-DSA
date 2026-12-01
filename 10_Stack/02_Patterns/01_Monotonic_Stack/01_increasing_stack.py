"""
Monotonic Increasing Stack — The Technique
Bottom se top tak: elements increase karte hain.

Use case:
  - Next Smaller Element (NSE)
  - Previous Smaller Element
  - Largest Rectangle in Histogram
  - Trapping Rain Water

Core behavior:
  Jab naya element stack top se CHOTA ho →
  stack top pop karo (order maintain karne ke liye)

Time: O(n) — har element at most ek baar push, ek baar pop
Space: O(n)
"""

# ============================================
# INCREASING STACK — MECHANICS
# ============================================

print("--- Increasing Stack Mechanics ---")

"""
Increasing stack (bottom → top: small → large):

  arr = [3, 1, 2, 4]

  i=0, val=3: stack=[]   → push 3     → [3]
  i=1, val=1: 1 < 3      → pop 3      → []
              stack empty → push 1    → [1]
  i=2, val=2: 2 > 1      → push 2    → [1, 2]
  i=3, val=4: 4 > 2      → push 4    → [1, 2, 4]

  Final stack: [1, 2, 4] ← strictly increasing bottom to top

  Key insight:
    Jab pop hota hai (3 se pehle 1 mila),
    woh pop hua element (3) ka NSE = current element (1)
"""

arr = [3, 1, 2, 4]
stack = []
print("Building increasing stack on", arr)
for i, val in enumerate(arr):
    while stack and stack[-1] > val:
        popped = stack.pop()
        print(f"  pop {popped} (because {val} < {popped})")
    stack.append(val)
    print(f"  push {val} → stack = {stack}")
print(f"Final stack: {stack}")


# ============================================
# APPLICATION: NEXT SMALLER ELEMENT
# ============================================

print("\n--- Application: Next Smaller Element ---")

def next_smaller_using_increasing(nums):
    """
    Monotonic Increasing stack se NSE:
    Jab chota element aaye → popped element ka NSE = current element

    Time: O(n), Space: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # indices

    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]  # nums[i] is NSE for nums[idx]
        stack.append(i)

    return result

print(next_smaller_using_increasing([4, 5, 2, 10, 8]))  # [2, 2, -1, 8, -1]
print(next_smaller_using_increasing([3, 1, 2, 4]))       # [1, -1, -1, -1]


# ============================================
# APPLICATION: PREVIOUS SMALLER ELEMENT
# ============================================

print("\n--- Application: Previous Smaller Element ---")

def previous_smaller_using_increasing(nums):
    """
    Left se right traverse karo.
    Stack mein values store karo.
    Current element ke liye: stack top = PSE (agar chhota hai).

    Time: O(n), Space: O(n)
    """
    result = [-1] * len(nums)
    stack = []  # values

    for i, val in enumerate(nums):
        while stack and stack[-1] >= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)

    return result

print(previous_smaller_using_increasing([4, 5, 2, 10, 8]))  # [-1, 4, -1, 2, 2]
print(previous_smaller_using_increasing([3, 1, 2, 4]))       # [-1, -1, 1, 2]
