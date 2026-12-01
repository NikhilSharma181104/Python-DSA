"""
Problem: Next Greater Element I
Number: LeetCode #496
Link: https://leetcode.com/problems/next-greater-element-i/
Difficulty: Easy
Companies: Amazon, Google, Microsoft, Facebook
Pattern: Monotonic Stack

For each element, find the next greater element to its right.
Return -1 if none exists.

Test Cases:
1. [2,1,2,4,3]  -> [4,2,4,-1,-1]
2. [1,3,2,4]    -> [3,4,4,-1]
3. [5,4,3,2,1]  -> [-1,-1,-1,-1,-1]  (descending, no NGE)
"""

def next_greater_element(arr):
    """
    Monotonic decreasing stack: store indices of elements waiting for NGE.
    When arr[i] > arr[stack top], pop and assign arr[i] as the NGE.
    Time:  O(n)  — each element pushed and popped at most once
    Space: O(n)  — stack holds at most n indices
    """
    n = len(arr)
    result = [-1] * n
    stack = []   # indices, decreasing by arr value

    for i in range(n):
        while stack and arr[stack[-1]] < arr[i]:
            idx = stack.pop()
            result[idx] = arr[i]
        stack.append(i)

    return result


def next_greater_element_circular(arr):
    """
    Circular array variant: traverse 2n indices using modulo.
    Time:  O(n)  — two passes, each element pushed/popped at most once
    Space: O(n)  — stack + result array
    """
    n = len(arr)
    result = [-1] * n
    stack = []

    for i in range(2 * n):
        idx = i % n
        while stack and arr[stack[-1]] < arr[idx]:
            result[stack.pop()] = arr[idx]
        if i < n:
            stack.append(idx)

    return result


print(next_greater_element([2, 1, 2, 4, 3]))   # [4, 2, 4, -1, -1]
print(next_greater_element([1, 3, 2, 4]))       # [3, 4, 4, -1]
print(next_greater_element([5, 4, 3, 2, 1]))   # [-1, -1, -1, -1, -1]

print(next_greater_element_circular([1, 2, 1]))  # [2, -1, 2]  LC 503
