"""
Find All Duplicates in an Array
LeetCode 442: https://leetcode.com/problems/find-all-duplicates-in-an-array/
Difficulty: Medium

Array of n integers in [1,n]. Each element appears once or twice.
Find all duplicates. O(n) time, O(1) extra space.

Test Cases:
1. [4,3,2,7,8,2,3,1]  -> [2,3]
2. [1,1,2]            -> [1]
3. [1]                -> []
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each element, count its occurrences — collect those with count 2
# ============================================================
def find_duplicates_brute(nums):
    result = []
    for i in range(len(nums)):
        count = 0
        for j in range(len(nums)):
            if nums[j] == nums[i]:
                count += 1
        if count == 2 and nums[i] not in result:
            result.append(nums[i])
    return result

# ============================================================
# BETTER — HashMap / HashSet
# Time: O(n) | Space: O(n)
# Improvement: count frequencies in one pass, collect those with count 2.
# ============================================================
def find_duplicates_hash(nums):
    seen = set()
    result = []
    for num in nums:
        if num in seen:
            result.append(num)
        seen.add(num)
    return result

# ============================================================
# OPTIMAL — Index Marking (Negation)
# Time: O(n) | Space: O(1)
# Improvement: use the array itself as a hash map.
# For each num, negate nums[abs(num)-1]. If it's already negative,
# abs(num) has been seen before → it's a duplicate.
# No extra space needed.
# ============================================================
def find_duplicates(nums):
    result = []
    for num in nums:
        idx = abs(num) - 1
        if nums[idx] < 0:
            result.append(abs(num))   # Already negated → duplicate
        else:
            nums[idx] = -nums[idx]    # Mark as seen
    return result


print(find_duplicates([4,3,2,7,8,2,3,1]))  # [2,3]
print(find_duplicates([1,1,2]))             # [1]
print(find_duplicates([1]))                 # []
