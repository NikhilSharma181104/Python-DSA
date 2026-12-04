"""
Contains Duplicate
LeetCode 217 — https://leetcode.com/problems/contains-duplicate/

Problem:
Array mein koi element do baar aata hai? True/False return karo.

Input: nums = [1,2,3,1]
Output: True

Input: nums = [1,2,3,4]
Output: False
"""

# ============================================
# APPROACH 1: HashSet
# Time: O(n), Space: O(n)
# ============================================

def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

# ============================================
# APPROACH 2: One-liner using set
# Time: O(n), Space: O(n)
# ============================================

def contains_duplicate_v2(nums):
    return len(nums) != len(set(nums))

# ============================================
# VARIATION: Contains Duplicate II (LC 219)
# Duplicate within k distance
# ============================================

"""
Problem: Koi do same elements hain jinke indices ka difference <= k?

Input: nums = [1,2,3,1], k = 3
Output: True → nums[0]=nums[3]=1, |0-3|=3 <= 3
"""

def contains_nearby_duplicate(nums, k):
    """
    HashMap: {value: last_seen_index}
    Time: O(n), Space: O(min(n, k))
    """
    last_seen = {}
    for i, num in enumerate(nums):
        if num in last_seen and i - last_seen[num] <= k:
            return True
        last_seen[num] = i
    return False

# ============================================
# TEST
# ============================================

print("--- Contains Duplicate ---")
tests = [
    ([1, 2, 3, 1], True),
    ([1, 2, 3, 4], False),
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
]
for nums, expected in tests:
    r1 = contains_duplicate(nums)
    r2 = contains_duplicate_v2(nums)
    status = "✓" if r1 == expected else "✗"
    print(f"{status} {nums} → set:{r1}, oneliner:{r2}")

print("\n--- Contains Nearby Duplicate ---")
print(contains_nearby_duplicate([1, 2, 3, 1], 3))    # True
print(contains_nearby_duplicate([1, 0, 1, 1], 1))    # True
print(contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2))  # False
