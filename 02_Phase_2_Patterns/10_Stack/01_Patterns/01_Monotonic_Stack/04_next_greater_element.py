"""
Next Greater Element I
LeetCode 496 — https://leetcode.com/problems/next-greater-element-i/

nums1 elements ka next greater element nums2 mein dhundo.

Input:  nums1=[4,1,2], nums2=[1,3,4,2]
Output: [-1,3,-1]
  4 → no greater element after 4 in nums2 → -1
  1 → 3 is next greater after 1 in nums2  → 3
  2 → no greater element after 2 in nums2 → -1

Approach: Monotonic Stack on nums2 → hashmap → answer for nums1

Time: O(n + m)
Space: O(n)
"""

# ============================================
# APPROACH 1: BRUTE FORCE
# Time: O(n * m), Space: O(1)
# ============================================

def next_greater_brute(nums1, nums2):
    """
    Har element ke liye nums2 mein find karo, phir aage search karo.
    """
    result = []
    for num in nums1:
        idx = nums2.index(num)
        found = -1
        for j in range(idx + 1, len(nums2)):
            if nums2[j] > num:
                found = nums2[j]
                break
        result.append(found)
    return result


# ============================================
# APPROACH 2: MONOTONIC STACK + HASHMAP
# Time: O(n + m), Space: O(n)
# ============================================

def next_greater_element(nums1, nums2):
    """
    Step 1: nums2 ke liye NGE hashmap banao using monotonic stack.
    Step 2: nums1 ke har element ka answer hashmap se lo.

    Monotonic Stack idea:
      Stack mein elements store karo jab tak smaller ho.
      Jab bada element mile → pop karke unka NGE = current element.

    Time: O(n + m)
    Space: O(n)
    """
    nge_map = {}   # num → next greater element in nums2
    stack = []     # decreasing stack (stores unresolved nums)

    for num in nums2:
        # Current num se chote saare elements ka NGE = num
        while stack and stack[-1] < num:
            nge_map[stack.pop()] = num
        stack.append(num)

    # Stack mein bache elements ka NGE = -1 (koi nahi mila)
    while stack:
        nge_map[stack.pop()] = -1

    return [nge_map[num] for num in nums1]


# ============================================
# TRACE
# ============================================

print("--- Trace: nums2=[1,3,4,2] ---")
nums2 = [1, 3, 4, 2]
stack = []
nge_map = {}

for num in nums2:
    print(f"  num={num}, stack={stack}", end="")
    while stack and stack[-1] < num:
        popped = stack.pop()
        nge_map[popped] = num
        print(f" → NGE[{popped}]={num}", end="")
    stack.append(num)
    print(f" → push {num}, stack={stack}")

while stack:
    nge_map[stack.pop()] = -1
print(f"  Remaining → NGE=-1")
print(f"  nge_map = {nge_map}")


# ============================================
# TESTS
# ============================================

print("\n--- Next Greater Element I ---")
print(next_greater_element([4, 1, 2], [1, 3, 4, 2]))   # [-1, 3, -1]
print(next_greater_element([2, 4], [1, 2, 3, 4]))       # [3, -1]

print("\n--- Brute Force (verify) ---")
print(next_greater_brute([4, 1, 2], [1, 3, 4, 2]))     # [-1, 3, -1]
