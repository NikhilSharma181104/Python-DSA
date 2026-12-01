"""
Previous Greater & Previous Smaller Element
Left side mein nearest greater/smaller dhundo.

PGE Input:  [1, 3, 2, 4]  → Output: [-1, -1, 3, -1]
PSE Input:  [1, 3, 2, 4]  → Output: [-1, 1, 1, 2]

Approach: Stack — check top BEFORE pushing (not after popping)
Time: O(n), Space: O(n)
"""

def previous_greater_element(nums):
    """Decreasing stack — top = PGE"""
    result = [-1] * len(nums)
    stack = []  # values, decreasing
    for i, val in enumerate(nums):
        while stack and stack[-1] <= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)
    return result

def previous_smaller_element(nums):
    """Increasing stack — top = PSE"""
    result = [-1] * len(nums)
    stack = []  # values, increasing
    for i, val in enumerate(nums):
        while stack and stack[-1] >= val:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(val)
    return result

print("--- Previous Greater Element ---")
print(previous_greater_element([1, 3, 2, 4]))    # [-1, -1, 3, -1]
print(previous_greater_element([4, 3, 2, 1]))    # [-1, 4, 3, 2]

print("\n--- Previous Smaller Element ---")
print(previous_smaller_element([1, 3, 2, 4]))    # [-1, 1, 1, 2]
print(previous_smaller_element([4, 3, 2, 1]))    # [-1, -1, -1, -1]
