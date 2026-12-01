"""
Next Greater Element II (Circular Array)
LeetCode 503 — https://leetcode.com/problems/next-greater-element-ii/

Circular array — wrap around hota hai.

Input:  [1, 2, 1]
Output: [2, -1, 2]
  1 → 2 (next greater)
  2 → -1 (no greater, even wrapping)
  1 → 2 (wraps around to find 2)

Approach: Double traversal (0 to 2n-1) using modulo

Time: O(n), Space: O(n)
"""

def next_greater_elements(nums):
    """
    Array ko conceptually double karo (0 to 2n-1).
    i % n → actual index.
    Stack mein indices store karo.

    Time: O(n), Space: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []   # indices

    for i in range(2 * n):
        actual = i % n
        while stack and nums[stack[-1]] < nums[actual]:
            idx = stack.pop()
            result[idx] = nums[actual]
        if i < n:
            stack.append(actual)   # sirf pehle pass mein push

    return result

print("--- Next Greater Element II (Circular) ---")
print(next_greater_elements([1, 2, 1]))      # [2, -1, 2]
print(next_greater_elements([1, 2, 3, 4, 3]))# [2, 3, 4, -1, 4]
print(next_greater_elements([5, 4, 3, 2, 1]))# [-1, 5, 5, 5, 5]
