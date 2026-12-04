"""
Sliding Window Maximum
LeetCode 239 — https://leetcode.com/problems/sliding-window-maximum/

Har window of size k ka maximum dhundo.

Input:  nums=[1,3,-1,-3,5,3,6,7], k=3
Output: [3,3,5,5,6,7]

Approach: Monotonic Decreasing Deque (stores indices)
- Front = index of max in current window
- Rear  = index of smallest recently seen

Time: O(n), Space: O(k)
"""

from collections import deque

# ============================================
# BRUTE FORCE
# Time: O(n*k), Space: O(1)
# ============================================

def max_sliding_window_brute(nums, k):
    n = len(nums)
    return [max(nums[i:i+k]) for i in range(n-k+1)]


# ============================================
# OPTIMAL: MONOTONIC DECREASING DEQUE
# Time: O(n), Space: O(k)
# ============================================

def max_sliding_window(nums, k):
    """
    Deque mein indices store karo (decreasing by nums value).

    Har step pe:
    1. Front: agar window ke bahar chala gaya → popleft
    2. Rear: agar nums[rear] < nums[i] → pop (useless smaller elements)
    3. Append i
    4. If window complete (i >= k-1): result mein nums[dq[0]] add karo

    Time: O(n) — har element max ek push, ek pop
    Space: O(k)
    """
    dq = deque()   # stores indices, front = max
    result = []

    for i in range(len(nums)):
        # Step 1: Out-of-window index remove karo
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Step 2: Rear se chote elements remove karo (useless)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        # Step 3: Current index push
        dq.append(i)

        # Step 4: Window complete — front = max
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ============================================
# TRACE
# ============================================

print("--- Sliding Window Max Trace: [1,3,-1,-3,5,3,6,7] k=3 ---")
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
dq = deque()
result = []

for i in range(len(nums)):
    print(f"  i={i} nums[i]={nums[i]:2}, dq_before={[nums[j] for j in dq]}", end="")

    while dq and dq[0] < i - k + 1:
        removed = dq.popleft()
        print(f" → remove_front({nums[removed]})", end="")

    while dq and nums[dq[-1]] < nums[i]:
        removed = dq.pop()
        print(f" → pop_rear({nums[removed]})", end="")

    dq.append(i)
    print(f" → push({nums[i]}), dq={[nums[j] for j in dq]}", end="")

    if i >= k - 1:
        result.append(nums[dq[0]])
        print(f"  ✅ max={nums[dq[0]]}", end="")
    print()

print(f"Result: {result}")


# ============================================
# TESTS
# ============================================

print("\n--- Sliding Window Maximum ---")
print(max_sliding_window([1,3,-1,-3,5,3,6,7], 3))  # [3,3,5,5,6,7]
print(max_sliding_window([1], 1))                    # [1]
print(max_sliding_window([1,-1], 1))                 # [1,-1]
print(max_sliding_window([9,11], 2))                 # [11]

print("\n--- Brute Force Verify ---")
print(max_sliding_window_brute([1,3,-1,-3,5,3,6,7], 3))
