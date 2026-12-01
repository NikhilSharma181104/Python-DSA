"""
Kadane's Algorithm — Maximum Subarray Sum
Classic dynamic programming / greedy algorithm.

Problem: Contiguous subarray dhundo jiska sum maximum ho.
Input:  [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6  (subarray [4, -1, 2, 1])

Core idea:
  Har position pe decide karo:
  "Kya main pichle subarray ko extend karun ya naya start karun?"
  max_ending_here = max(num, max_ending_here + num)

Time: O(n), Space: O(1)
"""

# ============================================
# BRUTE FORCE
# Time: O(n²), Space: O(1)
# ============================================

def max_subarray_brute(nums):
    n = len(nums)
    max_sum = float('-inf')
    for i in range(n):
        curr = 0
        for j in range(i, n):
            curr += nums[j]
            max_sum = max(max_sum, curr)
    return max_sum


# ============================================
# KADANE'S ALGORITHM
# Time: O(n), Space: O(1)
# ============================================

def max_subarray_kadane(nums):
    """
    max_ending_here: current subarray ka sum
    max_so_far: abhi tak ka best sum

    Decision at each step:
      Extend current subarray OR start fresh from current element?
      max_ending_here = max(num, max_ending_here + num)

    Time: O(n), Space: O(1)
    """
    max_ending_here = nums[0]
    max_so_far = nums[0]

    for num in nums[1:]:
        # Extend karo ya naya start karo
        max_ending_here = max(num, max_ending_here + num)
        max_so_far = max(max_so_far, max_ending_here)

    return max_so_far


# ============================================
# KADANE'S WITH SUBARRAY INDICES
# ============================================

def max_subarray_with_indices(nums):
    """Same algorithm but track start/end indices of best subarray."""
    max_ending_here = nums[0]
    max_so_far = nums[0]
    start = end = 0
    temp_start = 0

    for i in range(1, len(nums)):
        if nums[i] > max_ending_here + nums[i]:
            max_ending_here = nums[i]
            temp_start = i          # new subarray starts here
        else:
            max_ending_here += nums[i]

        if max_ending_here > max_so_far:
            max_so_far = max_ending_here
            start = temp_start
            end = i

    return max_so_far, nums[start:end+1]


# ============================================
# TRACE
# ============================================

print("--- Kadane's Trace: [-2,1,-3,4,-1,2,1,-5,4] ---")
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
meh = nums[0]
msf = nums[0]
print(f"  i=0: num={nums[0]}, meh={meh}, msf={msf}")
for i in range(1, len(nums)):
    num = nums[i]
    meh = max(num, meh + num)
    msf = max(msf, meh)
    decision = "start fresh" if num > meh else "extend"
    print(f"  i={i}: num={num:3}, meh={meh:3}, msf={msf:3}  ({decision})")
print(f"  Answer: {msf}")


# ============================================
# WHY KADANE'S WORKS
# ============================================

"""
Key insight:
  Agar max_ending_here negative ho jaye → chhod do, naya start karo.
  Because: koi bhi future element current negative sum ke saath extend
           karne se bura hoga, toh naya start better hai.

Mathematical view:
  dp[i] = max subarray ending at index i
  dp[i] = max(nums[i], dp[i-1] + nums[i])
  Answer = max(dp[0], dp[1], ..., dp[n-1])

Space optimization:
  dp[i] sirf dp[i-1] pe depend karta hai → sirf ek variable chahiye.
"""


# ============================================
# TESTS
# ============================================

print("\n--- Kadane's Algorithm ---")
print(max_subarray_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
print(max_subarray_kadane([1]))                                # 1
print(max_subarray_kadane([5, 4, -1, 7, 8]))                  # 23
print(max_subarray_kadane([-2, -1]))                          # -1 (all negative)

print("\n--- With Subarray Indices ---")
val, sub = max_subarray_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
print(f"Max sum: {val}, Subarray: {sub}")  # 6, [4,-1,2,1]

print("\n--- Brute Force Verify ---")
print(max_subarray_brute([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
