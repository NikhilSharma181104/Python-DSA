"""
Monotonic Decreasing Stack — The Technique
Bottom se top tak: elements decrease karte hain.

Use case:
  - Next Greater Element (NGE)
  - Previous Greater Element
  - Daily Temperatures
  - Stock Span
  - Asteroid Collision

Core behavior:
  Jab naya element stack top se BADA ho →
  stack top pop karo (order maintain karne ke liye)

Time: O(n) — har element at most ek baar push, ek baar pop
Space: O(n)
"""

# ============================================
# DECREASING STACK — MECHANICS
# ============================================

print("--- Decreasing Stack Mechanics ---")

"""
Decreasing stack (bottom → top: large → small):

  arr = [1, 3, 2, 4]

  i=0, val=1: stack=[]   → push 1    → [1]
  i=1, val=3: 3 > 1      → pop 1     → []
              stack empty → push 3   → [3]
  i=2, val=2: 2 < 3      → push 2   → [3, 2]
  i=3, val=4: 4 > 2      → pop 2    → [3]
              4 > 3       → pop 3    → []
              stack empty → push 4   → [4]

  Final stack: [4] ← only 4 remained

  Key insight:
    Jab pop hota hai (1 se pehle 3 mila),
    woh pop hua element (1) ka NGE = current element (3)
"""

arr = [1, 3, 2, 4]
stack = []
print("Building decreasing stack on", arr)
for i, val in enumerate(arr):
    while stack and stack[-1] < val:
        popped = stack.pop()
        print(f"  pop {popped} (because {val} > {popped}) → NGE[{popped}]={val}")
    stack.append(val)
    print(f"  push {val} → stack = {stack}")
print(f"Final stack: {stack}")


# ============================================
# APPLICATION: NEXT GREATER ELEMENT
# ============================================

print("\n--- Application: Next Greater Element ---")

def next_greater_using_decreasing(nums):
    """
    Monotonic Decreasing stack se NGE:
    Jab bada element aaye → popped element ka NGE = current element

    Time: O(n), Space: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # indices

    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]  # nums[i] is NGE for nums[idx]
        stack.append(i)

    return result

print(next_greater_using_decreasing([2, 1, 5, 3, 6]))   # [5, 5, 6, 6, -1]
print(next_greater_using_decreasing([4, 3, 2, 1]))       # [-1, -1, -1, -1]


# ============================================
# APPLICATION: PREVIOUS GREATER ELEMENT
# ============================================

print("\n--- Application: Previous Greater Element ---")

def previous_greater_using_decreasing(nums):
    """
    Left se right traverse karo.
    Stack top = PGE (agar bada hai).

    Time: O(n), Space: O(n)
    """
    result = [-1] * len(nums)
    stack = []  # values

    for i, val in enumerate(nums):
        while stack and stack[-1] <= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)

    return result

print(previous_greater_using_decreasing([2, 1, 5, 3, 6]))  # [-1, 2, -1, 5, -1]
print(previous_greater_using_decreasing([1, 3, 2, 4]))      # [-1, -1, 3, -1]


# ============================================
# COMPARISON TABLE
# ============================================

print("\n--- Increasing vs Decreasing Summary ---")

"""
                    Increasing Stack        Decreasing Stack
Stack order         small → large           large → small
  (bottom→top)

Pop condition       nums[top] > current     nums[top] < current

What pop gives      NSE (Next Smaller)      NGE (Next Greater)

Previous variant    PSE (Previous Smaller)  PGE (Previous Greater)

Problems            NSE, histogram, rain    NGE, temperatures, span
"""

print("Increasing stack → finds SMALLER elements (NSE, PSE)")
print("Decreasing stack → finds GREATER elements (NGE, PGE)")
