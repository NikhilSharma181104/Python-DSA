"""
3Sum
LeetCode 15: https://leetcode.com/problems/3sum/
Difficulty: Medium

Find all unique triplets that sum to zero.

Test Cases:
1. nums=[-1,0,1,2,-1,-4]  -> [[-1,-1,2],[-1,0,1]]
2. nums=[0,1,1]            -> []
3. nums=[0,0,0]            -> [[0,0,0]]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n³) | Space: O(n) for result set
# Try every triplet, use a set to avoid duplicates
# ============================================================
def three_sum_brute(nums):
    result = set()
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    result.add(tuple(sorted([nums[i], nums[j], nums[k]])))
    return [list(t) for t in result]

# ============================================================
# BETTER — Sort + HashSet per pair
# Time: O(n²) | Space: O(n)
# Improvement: fix one element, use a HashSet to find the complement
# of the second in O(1). Sort + dedup handles uniqueness.
# ============================================================
def three_sum_hash(nums):
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        seen = set()
        j = i + 1
        while j < n:
            complement = -(nums[i] + nums[j])
            if complement in seen:
                result.append([nums[i], complement, nums[j]])
                while j + 1 < n and nums[j] == nums[j+1]:
                    j += 1
            seen.add(nums[j])
            j += 1
    return result

# ============================================================
# OPTIMAL — Sort + Two Pointers
# Time: O(n²) | Space: O(1)
# Improvement over hash: same O(n²) time but O(1) extra space.
# Fix one element, use two pointers on the rest.
# Sorted order lets us skip duplicates cleanly without a set.
# ============================================================
def three_sum(nums):
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:   # Skip duplicate first element
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left+1]: 
                    left += 1
                while left < right and nums[right] == nums[right-1]: 
                    right -= 1
                left += 1
                right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1

    return result


print(three_sum([-1,0,1,2,-1,-4]))  # [[-1,-1,2],[-1,0,1]]
print(three_sum([0,1,1]))            # []
print(three_sum([0,0,0]))            # [[0,0,0]]
