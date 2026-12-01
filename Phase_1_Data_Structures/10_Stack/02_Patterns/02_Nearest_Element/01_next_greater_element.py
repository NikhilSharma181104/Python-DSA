"""
Next Greater Element I
LeetCode 496 — https://leetcode.com/problems/next-greater-element-i/

nums1 elements ka next greater element nums2 mein dhundo.

Input:  nums1=[4,1,2], nums2=[1,3,4,2]
Output: [-1,3,-1]

Approach: Monotonic Decreasing Stack on nums2 + HashMap
Time: O(n+m), Space: O(n)
"""

def next_greater_element(nums1, nums2):
    """
    Step 1: nums2 pe monotonic decreasing stack → NGE hashmap banao.
    Step 2: nums1 ke har element ka answer hashmap se lo.
    """
    nge_map = {}
    stack = []  # decreasing stack (values)

    for num in nums2:
        while stack and stack[-1] < num:
            nge_map[stack.pop()] = num
        stack.append(num)
    while stack:
        nge_map[stack.pop()] = -1

    return [nge_map[num] for num in nums1]

print("--- Next Greater Element I ---")
print(next_greater_element([4, 1, 2], [1, 3, 4, 2]))   # [-1, 3, -1]
print(next_greater_element([2, 4], [1, 2, 3, 4]))       # [3, -1]
