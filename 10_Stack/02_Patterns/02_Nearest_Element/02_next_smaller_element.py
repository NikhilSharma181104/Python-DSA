"""
Next Smaller Element
Custom problem (common interview question)

Input:  [4, 5, 2, 10, 8]
Output: [2, 2, -1, 8, -1]

Approach: Monotonic Increasing Stack
Time: O(n), Space: O(n)
"""

def next_smaller_element(nums):
    n = len(nums)
    result = [-1] * n
    stack = []  # increasing stack (indices)

    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)

    return result

print("--- Next Smaller Element ---")
print(next_smaller_element([4, 5, 2, 10, 8]))  # [2, 2, -1, 8, -1]
print(next_smaller_element([1, 2, 3, 4]))       # [-1, -1, -1, -1]
print(next_smaller_element([4, 3, 2, 1]))       # [3, 2, 1, -1]
