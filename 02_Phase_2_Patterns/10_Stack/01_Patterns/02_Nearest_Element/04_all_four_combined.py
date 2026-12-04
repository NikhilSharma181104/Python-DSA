"""
All Four Nearest Element Variants — Combined
NGE, NSE, PGE, PSE on the same array

Input:  [2, 1, 5, 3, 6]
NGE:    [5, 5, 6, 6, -1]   ← right side, first greater
NSE:    [1, -1, 3, -1, -1] ← right side, first smaller
PGE:    [-1, 2, -1, 5, -1] ← left side, first greater
PSE:    [-1, -1, 1, 1, 3]  ← left side, first smaller

Time: O(n) each, Space: O(n)
"""

def all_four(nums):
    n = len(nums)
    nge = [-1] * n
    nse = [-1] * n
    pge = [-1] * n
    pse = [-1] * n

    # NGE — decreasing stack
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            nge[stack.pop()] = nums[i]
        stack.append(i)

    # NSE — increasing stack
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            nse[stack.pop()] = nums[i]
        stack.append(i)

    # PGE — decreasing by value, check before push
    stack_v = []
    for i, val in enumerate(nums):
        while stack_v and stack_v[-1] <= val:
            stack_v.pop()
        pge[i] = stack_v[-1] if stack_v else -1
        stack_v.append(val)

    # PSE — increasing by value, check before push
    stack_v = []
    for i, val in enumerate(nums):
        while stack_v and stack_v[-1] >= val:
            stack_v.pop()
        pse[i] = stack_v[-1] if stack_v else -1
        stack_v.append(val)

    return nge, nse, pge, pse

print("--- All Four Variants ---")
nums = [2, 1, 5, 3, 6]
nge, nse, pge, pse = all_four(nums)
print(f"Input: {nums}")
print(f"NGE:   {nge}")   # [5, 5, 6, 6, -1]
print(f"NSE:   {nse}")   # [1, -1, 3, -1, -1]
print(f"PGE:   {pge}")   # [-1, 2, -1, 5, -1]
print(f"PSE:   {pse}")   # [-1, -1, 1, 1, 3]
