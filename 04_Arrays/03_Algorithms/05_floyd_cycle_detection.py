"""
Floyd's Cycle Detection — Find Duplicate Number in Array
LeetCode 287 — https://leetcode.com/problems/find-the-duplicate-number/

Array mein 1 to n numbers hain, ek duplicate hai.
Find karo bina array modify kiye aur O(1) space mein.

Input:  [1, 3, 4, 2, 2]  → 2
Input:  [3, 1, 3, 4, 2]  → 3

Key insight:
  Array ko linked list ki tarah treat karo:
  index i → nums[i] (pointer)
  Duplicate hoga → cycle hogi (two indices pointing to same value)

Same algorithm as Linked List Cycle II (LC 142),
applied to array index jumping.

Time: O(n), Space: O(1)
"""

# ============================================
# BRUTE FORCE (sort)
# Time: O(n log n), Space: O(1) — but modifies array
# ============================================

def find_duplicate_sort(nums):
    nums_copy = sorted(nums)
    for i in range(1, len(nums_copy)):
        if nums_copy[i] == nums_copy[i-1]:
            return nums_copy[i]
    return -1


# ============================================
# HASHSET APPROACH
# Time: O(n), Space: O(n)
# ============================================

def find_duplicate_set(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num)
    return -1


# ============================================
# FLOYD'S CYCLE DETECTION
# Time: O(n), Space: O(1)
# ============================================

def find_duplicate_floyd(nums):
    """
    Array ko graph ki tarah treat karo:
      i → nums[i]  (index i se jump karo nums[i] pe)

    Duplicate value = two different indices point to same next node
    → cycle forms

    Phase 1: slow/fast pointer se meeting point dhundo
    Phase 2: slow ko start pe reset karo, dono 1 step chalao
             → cycle start = duplicate

    Time: O(n), Space: O(1)
    """
    # Phase 1: Detect cycle
    slow = nums[0]
    fast = nums[0]
    while True:
        slow = nums[slow]            # 1 step
        fast = nums[nums[fast]]      # 2 steps
        if slow == fast:
            break

    # Phase 2: Find duplicate (cycle start)
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


# ============================================
# TRACE
# ============================================

print("--- Floyd's on Array Trace: [1,3,4,2,2] ---")
print("  Index:  0  1  2  3  4")
nums = [1, 3, 4, 2, 2]
print(f"  Value: {nums}")
print("  Graph: 0→1→3→2→4→2 (cycle at 2!)")
print()

slow = fast = nums[0]
step = 0
print("  Phase 1 (find meeting point):")
while True:
    slow = nums[slow]
    fast = nums[nums[fast]]
    step += 1
    print(f"    step {step}: slow={slow}, fast={fast}")
    if slow == fast:
        print(f"    → Met at {slow}")
        break

print("  Phase 2 (find cycle start):")
slow = nums[0]
step = 0
while slow != fast:
    slow = nums[slow]
    fast = nums[fast]
    step += 1
    print(f"    step {step}: slow={slow}, fast={fast}")
print(f"  → Duplicate = {slow}")


# ============================================
# TESTS
# ============================================

print("\n--- Find Duplicate Number ---")
print(find_duplicate_floyd([1, 3, 4, 2, 2]))  # 2
print(find_duplicate_floyd([3, 1, 3, 4, 2]))  # 3
print(find_duplicate_floyd([1, 1]))            # 1
print(find_duplicate_floyd([2, 2, 2, 2, 2]))  # 2

print("\n--- Verify ---")
test = [1, 3, 4, 2, 2]
print("Floyd:", find_duplicate_floyd(test))
print("Set:  ", find_duplicate_set(test))
