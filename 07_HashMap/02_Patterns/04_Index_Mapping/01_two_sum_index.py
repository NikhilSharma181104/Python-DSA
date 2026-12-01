"""
Two Sum — Index Mapping version
LeetCode 1 — https://leetcode.com/problems/two-sum/

Yahan focus hai INDEX store karne pe, complement dhundne pe nahi.

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
"""

# ============================================
# APPROACH: Store index in HashMap
# Time: O(n), Space: O(n)
# ============================================

"""
seen = {}  ← {value: index} store karo

i=0: num=2, complement=7 → 7 not in seen → seen={2:0}
i=1: num=7, complement=2 → 2 in seen! → return [seen[2], 1] = [0, 1]

seen mein index store kiya — isliye O(1) mein answer mila
"""

def two_sum(nums, target):
    seen = {}   # {value: index}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]   # seen[complement] = pehla index

        seen[num] = i   # index store karo

    return []

# ============================================
# VARIATION: All pairs with sum = target
# ============================================

def two_sum_all_pairs(nums, target):
    """
    Saare pairs return karo (indices nahi, values)
    """
    seen = set()
    result = []
    for num in nums:
        complement = target - num
        if complement in seen:
            result.append((complement, num))
        seen.add(num)
    return result

# ============================================
# TEST
# ============================================

print("--- Two Sum (Index Mapping) ---")
print(two_sum([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum([3, 2, 4], 6))        # [1, 2]
print(two_sum([3, 3], 6))           # [0, 1]

print("\n--- All Pairs ---")
print(two_sum_all_pairs([1, 2, 3, 4, 5], 6))  # [(1,5), (2,4)]
print(two_sum_all_pairs([1, 1, 2, 3], 4))     # [(1,3)]
