"""
Moore's Voting Algorithm — Majority Element
Find the element that appears more than n/2 times in O(n) time O(1) space.

Input:  [3, 2, 3]        → 3
Input:  [2, 2, 1, 1, 1, 2, 2] → 2

Core idea:
  Candidate aur count track karo.
  Jab count=0 → naya candidate.
  Jab same element → count++
  Jab different element → count--
  Majority element survive karta hai at the end.

Time: O(n), Space: O(1)
"""

# ============================================
# BRUTE FORCE (HashMap)
# Time: O(n), Space: O(n)
# ============================================

from collections import Counter

def majority_element_hashmap(nums):
    freq = Counter(nums)
    return max(freq, key=freq.get)


# ============================================
# MOORE'S VOTING ALGORITHM
# Time: O(n), Space: O(1)
# ============================================

def majority_element_moore(nums):
    """
    Phase 1: Candidate dhundo
      count=0 means koi current candidate nahi.
      Same as candidate → count++
      Different → count-- (cancel out)

    Phase 2: Verify (agar guarantee ho ki majority exists → skip)
      Candidate ki count check karo.

    Why it works:
      Majority element > n/2 times aata hai.
      Baaki saare elements combine karke bhi majority ko cancel
      nahi kar sakte — majority survive karta hai.

    Time: O(n), Space: O(1)
    """
    # Phase 1: Find candidate
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)

    # Phase 2: Verify (problem guarantees majority exists, so skip here)
    return candidate


# ============================================
# MOORE'S WITH VERIFICATION (no guarantee)
# ============================================

def majority_element_safe(nums):
    """Returns majority element or None if no majority exists."""
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)

    # Verify
    if nums.count(candidate) > len(nums) // 2:
        return candidate
    return None


# ============================================
# TRACE
# ============================================

print("--- Moore's Voting Trace: [2,2,1,1,1,2,2] ---")
nums = [2, 2, 1, 1, 1, 2, 2]
candidate = None
count = 0
for i, num in enumerate(nums):
    if count == 0:
        candidate = num
        print(f"  i={i}: num={num} → new candidate={candidate}, count=0", end="")
    else:
        print(f"  i={i}: num={num}, candidate={candidate}", end="")
    count += (1 if num == candidate else -1)
    print(f" → count={count}")
print(f"  Candidate: {candidate}")


# ============================================
# TESTS
# ============================================

print("\n--- Moore's Voting Algorithm ---")
print(majority_element_moore([3, 2, 3]))              # 3
print(majority_element_moore([2, 2, 1, 1, 1, 2, 2])) # 2
print(majority_element_moore([1]))                    # 1

print("\n--- No Majority Case ---")
print(majority_element_safe([1, 2, 3]))   # None (no majority)
print(majority_element_safe([1, 1, 2]))   # 1

print("\n--- HashMap Verify ---")
print(majority_element_hashmap([2, 2, 1, 1, 1, 2, 2]))  # 2
