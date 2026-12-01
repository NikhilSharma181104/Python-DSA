# ============================================================
# Kadane's Algorithm — Maximum Subarray
# ============================================================
# dp[i] = max subarray sum ENDING at index i
# dp[i] = max(nums[i],  dp[i-1] + nums[i])
#          start fresh   extend previous
#
# nums = [-2,1,-3,4,-1,2,1,-5,4]
#   i=0: max_here=-2  max_so_far=-2
#   i=1: max_here=1   max_so_far=1
#   i=2: max_here=-2  max_so_far=1
#   i=3: max_here=4   max_so_far=4
#   i=4: max_here=3   max_so_far=4
#   i=5: max_here=5   max_so_far=5
#   i=6: max_here=6   max_so_far=6  ← answer (subarray [4,-1,2,1])
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. Maximum Subarray  (LeetCode 53 - Medium)
# ----------------------------------------------------------
def max_subarray(nums: List[int]) -> int:
    max_here = max_so_far = nums[0]
    for num in nums[1:]:
        max_here  = max(num, max_here + num)
        max_so_far = max(max_so_far, max_here)
    return max_so_far


def max_subarray_with_indices(nums: List[int]):
    """Return (max_sum, start_idx, end_idx) of the subarray."""
    max_here = max_so_far = nums[0]
    start = end = temp_start = 0

    for i in range(1, len(nums)):
        if nums[i] > max_here + nums[i]:
            max_here   = nums[i]
            temp_start = i
        else:
            max_here += nums[i]

        if max_here > max_so_far:
            max_so_far = max_here
            start      = temp_start
            end        = i

    return max_so_far, start, end


# ----------------------------------------------------------
# 2. Maximum Product Subarray  (LeetCode 152 - Medium)
# ----------------------------------------------------------
# Negative * Negative = Positive — track BOTH min and max.
# max_prod[i] = max(nums[i], max_prod[i-1]*nums[i], min_prod[i-1]*nums[i])
# min_prod[i] = min(nums[i], max_prod[i-1]*nums[i], min_prod[i-1]*nums[i])
# ----------------------------------------------------------
def max_product(nums: List[int]) -> int:
    max_here = min_here = result = nums[0]
    for num in nums[1:]:
        candidates = (num, max_here * num, min_here * num)
        max_here   = max(candidates)
        min_here   = min(candidates)
        result     = max(result, max_here)
    return result


# ----------------------------------------------------------
# 3. Maximum Sum Circular Subarray  (LeetCode 918 - Medium)
# ----------------------------------------------------------
# Either the max subarray is:
#   a) Non-wrapping: standard Kadane's
#   b) Wrapping:     total_sum - min_subarray_sum
# Edge case: if all numbers are negative, return max (case a).
# ----------------------------------------------------------
def max_subarray_circular(nums: List[int]) -> int:
    total     = sum(nums)
    max_here  = max_so_far = nums[0]
    min_here  = min_so_far = nums[0]

    for num in nums[1:]:
        max_here  = max(num, max_here + num)
        max_so_far = max(max_so_far, max_here)
        min_here  = min(num, min_here + num)
        min_so_far = min(min_so_far, min_here)

    # If all negative, max_so_far is the answer (don't use circular)
    if max_so_far < 0:
        return max_so_far
    return max(max_so_far, total - min_so_far)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Max Subarray ===")
    cases = [
        ([-2,1,-3,4,-1,2,1,-5,4], 6),
        ([1],                       1),
        ([5,4,-1,7,8],             23),
    ]
    for nums, exp in cases:
        r, s, e = max_subarray_with_indices(nums)
        ok = "✓" if r == exp else "✗"
        print(f"  {nums} → sum={r}, subarray={nums[s:e+1]}  {ok}")

    print("\n=== Max Product Subarray ===")
    for nums, exp in [([2,3,-2,4],6),([-2,0,-1],0),([-2,3,-4],24)]:
        r = max_product(nums)
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Max Circular Subarray ===")
    for nums, exp in [([1,-2,3,-2],3),([5,-3,5],10),([-3,-2,-3],-2)]:
        r = max_subarray_circular(nums)
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")
