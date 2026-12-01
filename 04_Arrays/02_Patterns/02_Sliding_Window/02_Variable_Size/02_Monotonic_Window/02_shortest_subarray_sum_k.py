"""
Shortest Subarray with Sum at Least K
LeetCode 862: https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/
Difficulty: Hard

Find shortest subarray with sum >= k. Array can have negatives.

Test Cases:
1. nums=[2,-1,2], k=3  -> 3
2. nums=[1,2], k=4     -> -1
3. nums=[1], k=1       -> 1
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, check if sum >= k
# ============================================================
def shortest_subarray_brute(nums, k):
    n = len(nums)
    result = float('inf')
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += nums[j]
            if curr >= k:
                result = min(result, j - i + 1)
                break   # Extending further only makes it longer
    return result if result != float('inf') else -1

# ============================================================
# BETTER — Prefix Sum + Two Pointers (fails with negatives)
# Time: O(n) | Space: O(n)
# Works only for non-negative arrays. Shown here for contrast.
# ============================================================
def shortest_subarray_positive_only(nums, k):
    """Only correct when all nums >= 0."""
    left = curr = 0
    result = float('inf')
    for right in range(len(nums)):
        curr += nums[right]
        while curr >= k:
            result = min(result, right - left + 1)
            curr -= nums[left]
            left += 1
    return result if result != float('inf') else -1

# ============================================================
# OPTIMAL — Prefix Sum + Monotonic Deque
# Time: O(n) | Space: O(n)
# Improvement: build prefix sums to handle negatives.
# Use a monotonically increasing deque of prefix indices.
# For each i, pop from front while prefix[i]-prefix[front] >= k
# (valid subarray found). Pop from back while prefix[back] >= prefix[i]
# (back can never give a shorter answer than i for future windows).
# ============================================================
from collections import deque

def shortest_subarray(nums, k):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + nums[i]

    result = float('inf')
    dq = deque()    # Indices into prefix[], monotonically increasing values

    for i in range(n + 1):
        # Front of deque: check if valid subarray found
        while dq and prefix[i] - prefix[dq[0]] >= k:
            result = min(result, i - dq.popleft())

        # Maintain increasing order — remove useless back entries
        while dq and prefix[dq[-1]] >= prefix[i]:
            dq.pop()

        dq.append(i)

    return result if result != float('inf') else -1


print(shortest_subarray([2,-1,2], 3))   # 3
print(shortest_subarray([1,2], 4))      # -1
print(shortest_subarray([1], 1))        # 1
