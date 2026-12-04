"""
Contiguous Array (Equal 0s and 1s)
LeetCode 525 — https://leetcode.com/problems/contiguous-array/

Given a binary array, find the maximum length subarray with equal
number of 0s and 1s.

Input:  [0, 1]
Output: 2

Input:  [0, 1, 0]
Output: 2  ([0,1] or [1,0])

Input:  [0, 0, 1, 0, 0, 0, 1, 1]
Output: 6

Approach: Prefix Sum + HashMap
- 0 ko -1 maano, 1 ko +1
- prefix sum track karo
- Same prefix sum dobara mile → subarray between them has sum 0
  → equal 0s and 1s

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def find_max_length(nums):
    """
    0 → -1, 1 → +1 transform karo.
    prefix_sum ka first occurrence store karo.
    Same prefix_sum dobara mile → length = i - first_seen[prefix_sum]

    Time: O(n)
    Space: O(n)
    """
    # prefix_sum → first index where this sum was seen
    first_seen = {0: -1}   # sum=0 at index -1 (before array starts)
    prefix_sum = 0
    max_len = 0

    for i, num in enumerate(nums):
        prefix_sum += 1 if num == 1 else -1

        if prefix_sum in first_seen:
            length = i - first_seen[prefix_sum]
            max_len = max(max_len, length)
        else:
            first_seen[prefix_sum] = i

    return max_len


# ============================================
# TRACE
# ============================================

print("--- Trace: [0,1,0,1,1,0] ---")
nums = [0, 1, 0, 1, 1, 0]
first_seen = {0: -1}
prefix_sum = 0

for i, num in enumerate(nums):
    prefix_sum += 1 if num == 1 else -1
    print(f"  i={i}, num={num}, prefix_sum={prefix_sum}", end="")
    if prefix_sum in first_seen:
        length = i - first_seen[prefix_sum]
        print(f" → seen before at {first_seen[prefix_sum]}, length={length}")
    else:
        first_seen[prefix_sum] = i
        print(f" → first time, store index {i}")


# ============================================
# TESTS
# ============================================

print("\n--- Contiguous Array ---")
print(find_max_length([0, 1]))                   # 2
print(find_max_length([0, 1, 0]))                # 2
print(find_max_length([0, 0, 1, 0, 0, 0, 1, 1]))# 6
print(find_max_length([0, 0, 0, 0]))             # 0
print(find_max_length([0, 1, 0, 1, 1, 0]))       # 6
