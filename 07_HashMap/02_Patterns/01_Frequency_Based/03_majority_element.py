"""
Majority Element
LeetCode 169 — https://leetcode.com/problems/majority-element/

Problem:
Array mein wo element dhundo jo n/2 se zyada baar aata hai.
(Guaranteed ki ek majority element hamesha exist karta hai)

Input: nums = [3,2,3]
Output: 3

Input: nums = [2,2,1,1,1,2,2]
Output: 2
"""

from collections import Counter

# ============================================
# APPROACH 1: HashMap Frequency
# Time: O(n), Space: O(n)
# ============================================

def majority_element_v1(nums):
    freq = Counter(nums)
    n = len(nums)
    for num, count in freq.items():
        if count > n // 2:
            return num
    return -1

# ============================================
# APPROACH 2: Boyer-Moore Voting Algorithm
# Time: O(n), Space: O(1) — best approach!
# ============================================

"""
Idea:
- candidate aur count track karo
- Agar count == 0 → naya candidate
- Agar current == candidate → count++
- Else → count--

Intuition: majority element ke votes itne zyada hain ki
           baaki sab milke bhi cancel nahi kar sakte

[2, 2, 1, 1, 1, 2, 2]
candidate=2, count=1
candidate=2, count=2
candidate=2, count=1 (1 ne cancel kiya)
candidate=2, count=0 (1 ne cancel kiya)
candidate=1, count=1 (new candidate)
candidate=1, count=0 (2 ne cancel kiya)
candidate=2, count=1 (new candidate)
Final candidate = 2 ✓
"""

def majority_element_v2(nums):
    candidate = None
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate

# ============================================
# TEST
# ============================================

print("--- Majority Element ---")
tests = [
    ([3, 2, 3], 3),
    ([2, 2, 1, 1, 1, 2, 2], 2),
    ([1], 1),
    ([1, 1, 2], 1),
]

for nums, expected in tests:
    r1 = majority_element_v1(nums)
    r2 = majority_element_v2(nums)
    status = "✓" if r1 == expected else "✗"
    print(f"{status} {nums} → HashMap:{r1}, Boyer-Moore:{r2} (expected:{expected})")
