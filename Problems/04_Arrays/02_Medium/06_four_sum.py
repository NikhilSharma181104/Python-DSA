"""
Problem: 4Sum
Number: LeetCode #18
Link: https://leetcode.com/problems/4sum/
Difficulty: Medium
Companies: Amazon, Adobe, Google
Pattern: Two Pointers + Sorting

Test Cases:
1. nums=[1,0,-1,0,-2,2], target=0  -> [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
2. nums=[2,2,2,2,2],     target=8  -> [[2,2,2,2]]
3. nums=[0,0,0,0],       target=0  -> [[0,0,0,0]]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n⁴) | Space: O(n) for result set
# Try every combination of 4 indices, use set to avoid duplicates
# ============================================================
def four_sum_brute(nums, target):
    result = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                for l in range(k+1, n):
                    if nums[i]+nums[j]+nums[k]+nums[l] == target:
                        result.add(tuple(sorted([nums[i],nums[j],nums[k],nums[l]])))
    return [list(t) for t in result]

# ============================================================
# BETTER — Sort + HashSet per triplet
# Time: O(n³) | Space: O(n)
# Improvement: fix two elements, use a HashSet to find the fourth.
# ============================================================
def four_sum_hash(nums, target):
    nums.sort()
    result = set()
    n = len(nums)
    for i in range(n-2):
        for j in range(i+1, n-1):
            seen = set()
            for k in range(j+1, n):
                complement = target - nums[i] - nums[j] - nums[k]
                if complement in seen:
                    result.add(tuple(sorted([nums[i],nums[j],complement,nums[k]])))
                seen.add(nums[k])
    return [list(t) for t in result]

# ============================================================
# OPTIMAL — Sort + Two Pointers
# Time: O(n³) | Space: O(1)
# Improvement: same O(n³) as hash approach but O(1) extra space.
# Fix two outer pointers, use two-pointer scan for the inner pair.
# Sorted order enables clean duplicate skipping without a set.
# ============================================================
def four_sum(nums, target):
    nums.sort()
    result = []
    n = len(nums)

    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j-1]:
                continue
            left, right = j + 1, n - 1
            while left < right:
                s = nums[i] + nums[j] + nums[left] + nums[right]
                if s == target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]: left += 1
                    while left < right and nums[right] == nums[right-1]: right -= 1
                    left += 1; right -= 1
                elif s < target:
                    left += 1
                else:
                    right -= 1

    return result


print(four_sum([1,0,-1,0,-2,2], 0))   # [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
print(four_sum([2,2,2,2,2], 8))        # [[2,2,2,2]]
print(four_sum([0,0,0,0], 0))          # [[0,0,0,0]]
