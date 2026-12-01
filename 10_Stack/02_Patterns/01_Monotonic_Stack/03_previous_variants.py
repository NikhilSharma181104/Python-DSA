"""
Previous Greater & Previous Smaller Element
Using Monotonic Stack

Previous Greater Element (PGE):
  Input:  [1, 3, 2, 4]
  Output: [-1, -1, 3, -1]
  (pehla element jo LEFT side mein bada ho)

Previous Smaller Element (PSE):
  Input:  [1, 3, 2, 4]
  Output: [-1, 1, 1, 2]
  (pehla element jo LEFT side mein chota ho)

Key Difference from NGE/NSE:
  NGE/NSE: right side dhundo → traverse left to right, pop on condition
  PGE/PSE: left side dhundo  → traverse left to right, check BEFORE push

Time: O(n), Space: O(n)
"""

# ============================================
# PREVIOUS GREATER ELEMENT (PGE)
# Uses Decreasing Stack
# ============================================

def previous_greater_element(nums):
    """
    Decreasing stack (bottom→top: large→small).
    Har element ke liye: stack top = PGE (agar bada hai).
    Chote elements pop karo, phir push karo.

    Time: O(n), Space: O(n)
    """
    result = [-1] * len(nums)
    stack = []   # values, decreasing

    for i, val in enumerate(nums):
        # Stack se un elements ko pop karo jo current se chote/equal hain
        while stack and stack[-1] <= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)

    return result


# ============================================
# PREVIOUS SMALLER ELEMENT (PSE)
# Uses Increasing Stack
# ============================================

def previous_smaller_element(nums):
    """
    Increasing stack (bottom→top: small→large).
    Har element ke liye: stack top = PSE (agar chota hai).
    Bade elements pop karo, phir push karo.

    Time: O(n), Space: O(n)
    """
    result = [-1] * len(nums)
    stack = []   # values, increasing

    for i, val in enumerate(nums):
        # Stack se un elements ko pop karo jo current se bade/equal hain
        while stack and stack[-1] >= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)

    return result


# ============================================
# ALL FOUR VARIANTS SIDE BY SIDE
# ============================================

def all_four_variants(nums):
    """Ek hi array pe saare 4 variants compute karo."""
    n = len(nums)
    nge = [-1] * n   # Next Greater
    nse = [-1] * n   # Next Smaller
    pge = [-1] * n   # Previous Greater
    pse = [-1] * n   # Previous Smaller

    stack = []
    # NGE — decreasing stack, left to right
    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            nge[stack.pop()] = nums[i]
        stack.append(i)
    stack.clear()

    # NSE — increasing stack, left to right
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            nse[stack.pop()] = nums[i]
        stack.append(i)
    stack.clear()

    # PGE — decreasing stack, check before push
    stack_vals = []
    for i, val in enumerate(nums):
        while stack_vals and stack_vals[-1] <= val:
            stack_vals.pop()
        pge[i] = stack_vals[-1] if stack_vals else -1
        stack_vals.append(val)
    stack_vals.clear()

    # PSE — increasing stack, check before push
    for i, val in enumerate(nums):
        while stack_vals and stack_vals[-1] >= val:
            stack_vals.pop()
        pse[i] = stack_vals[-1] if stack_vals else -1
        stack_vals.append(val)

    return nge, nse, pge, pse


# ============================================
# TRACE
# ============================================

print("--- PGE Trace: [1,3,2,4] ---")
nums = [1, 3, 2, 4]
stack = []
for i, val in enumerate(nums):
    while stack and stack[-1] <= val:
        stack.pop()
    pge = stack[-1] if stack else -1
    stack.append(val)
    print(f"  i={i}, val={val}, stack={stack}, PGE={pge}")


# ============================================
# TESTS
# ============================================

print("\n--- Previous Greater Element ---")
print(previous_greater_element([1, 3, 2, 4]))    # [-1, -1, 3, -1]
print(previous_greater_element([4, 3, 2, 1]))    # [-1, 4, 3, 2]
print(previous_greater_element([1, 2, 3, 4]))    # [-1, -1, -1, -1]

print("\n--- Previous Smaller Element ---")
print(previous_smaller_element([1, 3, 2, 4]))    # [-1, 1, 1, 2]
print(previous_smaller_element([4, 3, 2, 1]))    # [-1, -1, -1, -1]
print(previous_smaller_element([1, 2, 3, 4]))    # [-1, 1, 2, 3]

print("\n--- All Four Variants on [2,1,5,3,6] ---")
nge, nse, pge, pse = all_four_variants([2, 1, 5, 3, 6])
print(f"NGE: {nge}")   # [5, 5, 6, 6, -1]
print(f"NSE: {nse}")   # [1, -1, 3, -1, -1]
print(f"PGE: {pge}")   # [-1, 2, -1, 5, -1]
print(f"PSE: {pse}")   # [-1, -1, 1, 1, 3]
