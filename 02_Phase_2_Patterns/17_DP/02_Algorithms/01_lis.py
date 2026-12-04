# ============================================================
# Longest Increasing Subsequence (LIS)
# ============================================================
# Find the length of the longest strictly increasing subsequence.
# nums = [10,9,2,5,3,7,101,18]  →  4  ([2,3,7,101])
#
# Approach 1: DP  O(n²)
#   dp[i] = length of LIS ending at index i
#   dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
#
# Approach 2: Patience Sort (Binary Search)  O(n log n)
#   Maintain a 'tails' array where tails[i] = smallest tail of
#   all increasing subsequences of length i+1.
#   For each num: binary search for its position in tails.
#
# Time: O(n²) DP,  O(n log n) binary search
# Space: O(n)
# ============================================================

from bisect import bisect_left
from typing import List


# ----------------------------------------------------------
# Approach 1: DP  O(n²)
# ----------------------------------------------------------
def lis_dp(nums: List[int]) -> int:
    if not nums:
        return 0
    n  = len(nums)
    dp = [1] * n   # every element is a subsequence of length 1

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


# ----------------------------------------------------------
# Approach 2: Patience Sort  O(n log n)
# ----------------------------------------------------------
def lis_binary(nums: List[int]) -> int:
    """
    tails[i] = smallest ending element of all increasing
               subsequences of length i+1 seen so far.

    nums = [10,9,2,5,3,7,101,18]
      10  → tails=[10]
       9  → replace 10 → tails=[9]
       2  → replace 9  → tails=[2]
       5  → append     → tails=[2,5]
       3  → replace 5  → tails=[2,3]
       7  → append     → tails=[2,3,7]
     101  → append     → tails=[2,3,7,101]
      18  → replace 101→ tails=[2,3,7,18]
    LIS length = len(tails) = 4
    """
    tails = []
    for num in nums:
        pos = bisect_left(tails, num)   # find first pos >= num
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num            # replace with smaller tail
    return len(tails)


# ----------------------------------------------------------
# Bonus: reconstruct actual LIS
# ----------------------------------------------------------
def lis_reconstruct(nums: List[int]) -> List[int]:
    n      = len(nums)
    dp     = [1] * n
    parent = [-1] * n

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i]     = dp[j] + 1
                parent[i] = j

    # Find end of LIS
    end = max(range(n), key=lambda i: dp[i])
    lis = []
    while end != -1:
        lis.append(nums[end])
        end = parent[end]
    return lis[::-1]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    cases = [
        ([10,9,2,5,3,7,101,18], 4),
        ([0,1,0,3,2,3],         4),
        ([7,7,7,7],             1),
        ([1,3,6,7,9,4,10,5,6], 6),
    ]
    for nums, expected in cases:
        d = lis_dp(nums)
        b = lis_binary(nums)
        seq = lis_reconstruct(nums)
        ok = "✓" if d == b == expected else "✗"
        print(f"  {nums} → dp={d}, bin={b}, seq={seq}  {ok}")
