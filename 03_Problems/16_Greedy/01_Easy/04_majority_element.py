# ============================================================
# Majority Element  (LeetCode 169 - Easy)
# ============================================================
# Find the element that appears more than n/2 times.
# Guaranteed to always exist.
#
# Boyer-Moore Voting Algorithm (Greedy):
# Maintain a candidate and a count.
# - If count == 0: new candidate = current element.
# - If element == candidate: count++
# - Else: count--
#
# Intuition: the majority element "survives" all cancellations
# because it appears more than all others combined.
#
# nums = [2,2,1,1,1,2,2]
#   i=0: cand=2, count=1
#   i=1: cand=2, count=2
#   i=2: 1≠2, count=1
#   i=3: 1≠2, count=0
#   i=4: count=0 → cand=1, count=1
#   i=5: 2≠1, count=0
#   i=6: count=0 → cand=2, count=1
#   Answer: 2  ✓
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def majority_element(nums: List[int]) -> int:
    """
    >>> majority_element([3,2,3])
    3
    >>> majority_element([2,2,1,1,1,2,2])
    2
    >>> majority_element([1])
    1
    """
    candidate = nums[0]
    count      = 1

    for num in nums[1:]:
        if count == 0:
            candidate = num
            count     = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


# ----------------------------------------------------------
# Variant: majority element > n/3 times (LC 229)
# ----------------------------------------------------------
def majority_element_n3(nums: List[int]) -> List[int]:
    """
    Return all elements appearing more than n/3 times.
    At most 2 such elements can exist.
    Uses extended Boyer-Moore with two candidates.

    >>> sorted(majority_element_n3([3,2,3]))
    [3]
    >>> sorted(majority_element_n3([1,1,1,3,3,2,2,2]))
    [1, 2]
    """
    cand1, cand2   = None, None
    count1, count2 = 0, 0

    for num in nums:
        if num == cand1:
            count1 += 1
        elif num == cand2:
            count2 += 1
        elif count1 == 0:
            cand1, count1 = num, 1
        elif count2 == 0:
            cand2, count2 = num, 1
        else:
            count1 -= 1
            count2 -= 1

    # Verification pass (candidates may not be valid majority)
    threshold = len(nums) // 3
    return [c for c in (cand1, cand2)
            if c is not None and nums.count(c) > threshold]


if __name__ == "__main__":
    print("=== LC 169 — Majority Element (> n/2) ===")
    cases_169 = [
        ([3,2,3],       3),
        ([2,2,1,1,1,2,2], 2),
        ([1],           1),
        ([1,1,2],       1),
    ]
    for nums, exp in cases_169:
        r = majority_element(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== LC 229 — Majority Element (> n/3) ===")
    cases_229 = [
        ([3,2,3],         [3]),
        ([1,1,1,3,3,2,2,2], [1,2]),
        ([1],             [1]),
    ]
    for nums, exp in cases_229:
        r = sorted(majority_element_n3(nums[:]))
        print(f"  {nums} → {r}  {'✓' if r==sorted(exp) else '✗'}")
