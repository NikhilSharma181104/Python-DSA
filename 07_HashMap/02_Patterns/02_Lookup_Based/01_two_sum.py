"""
Two Sum
LeetCode 1 — https://leetcode.com/problems/two-sum/

Problem:
Array mein do numbers dhundo jinका sum = target.
Unke indices return karo.

Input: nums = [2,7,11,15], target = 9
Output: [0,1] → nums[0]+nums[1] = 2+7 = 9

Input: nums = [3,2,4], target = 6
Output: [1,2] → nums[1]+nums[2] = 2+4 = 6
"""

# ============================================
# APPROACH: HashMap Lookup
# Time: O(n), Space: O(n)
# ============================================

"""
Idea:
- Har element ke liye complement = target - num
- Agar complement pehle se seen mein hai → pair mila!
- Nahi to current element ko seen mein store karo

nums = [2, 7, 11, 15], target = 9

i=0: num=2, complement=7 → 7 not in seen → seen={2:0}
i=1: num=7, complement=2 → 2 in seen! → return [seen[2], 1] = [0, 1] ✓
"""

def two_sum(nums, target):
    seen = {}   # {value: index}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []

# ============================================
# TEST
# ============================================

print("--- Two Sum ---")
tests = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([1, 2, 3, 4, 5], 9, [3, 4]),
]

for nums, target, expected in tests:
    result = two_sum(nums, target)
    status = "✓" if result == expected else "✗"
    print(f"{status} nums={nums}, target={target} → {result} (expected:{expected})")
