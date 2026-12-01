"""
Next Smaller Element
Custom problem (common interview question)

Har element ke liye pehla element dhundo jo usse chota ho (right side).

Input:  [4, 5, 2, 10, 8]
Output: [2, 2, -1, 8, -1]
  4 → 2 (first smaller to right)
  5 → 2
  2 → -1 (no smaller element to the right)
  10 → 8
  8 → -1

Approach: Monotonic Decreasing Stack

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def next_smaller_element(nums):
    """
    Monotonic Decreasing Stack:
    Stack mein elements store karo jab tak bade hon.
    Jab chota element mile → pop karke unka NSE = current element.

    Difference from NGE:
      NGE: while stack[-1] < num  (pop smaller elements)
      NSE: while stack[-1] > num  (pop larger elements)

    Time: O(n)
    Space: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []   # stores indices

    for i in range(n):
        # nums[i] se bade saare elements ka NSE = nums[i]
        while stack and nums[stack[-1]] > nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)

    # Stack mein bache elements → NSE = -1 (already initialized)
    return result


# ============================================
# PREVIOUS SMALLER ELEMENT (bonus)
# ============================================

def previous_smaller_element(nums):
    """
    Left side mein pehla chota element dhundo.
    Right se left traverse karne ki zaroorat nahi —
    left se right traverse karo, current element ke liye
    stack se check karo.

    Time: O(n), Space: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []   # stores values (not indices)

    for i in range(n):
        # Stack se bade elements pop karo (unneeded)
        while stack and stack[-1] >= nums[i]:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(nums[i])

    return result


# ============================================
# TRACE
# ============================================

print("--- Trace NSE: [4,5,2,10,8] ---")
nums = [4, 5, 2, 10, 8]
n = len(nums)
result = [-1] * n
stack = []

for i in range(n):
    print(f"  i={i}, num={nums[i]}, stack={[nums[j] for j in stack]}", end="")
    while stack and nums[stack[-1]] > nums[i]:
        idx = stack.pop()
        result[idx] = nums[i]
        print(f" → NSE[{nums[idx]}]={nums[i]}", end="")
    stack.append(i)
    print(f" → push {nums[i]}")
print(f"  Result: {result}")


# ============================================
# TESTS
# ============================================

print("\n--- Next Smaller Element ---")
print(next_smaller_element([4, 5, 2, 10, 8]))   # [2, 2, -1, 8, -1]
print(next_smaller_element([1, 2, 3, 4]))        # [-1, -1, -1, -1]
print(next_smaller_element([4, 3, 2, 1]))        # [3, 2, 1, -1]

print("\n--- Previous Smaller Element ---")
print(previous_smaller_element([4, 5, 2, 10, 8]))  # [-1, 4, -1, 2, 2]
print(previous_smaller_element([1, 2, 3, 4]))      # [-1, 1, 2, 3]
