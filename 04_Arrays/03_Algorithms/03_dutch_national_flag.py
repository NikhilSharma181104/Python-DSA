"""
Dutch National Flag Algorithm — 3-way Partition
Sort an array of 0s, 1s, and 2s in a single pass.
LeetCode 75 — https://leetcode.com/problems/sort-colors/

Input:  [2, 0, 2, 1, 1, 0]
Output: [0, 0, 1, 1, 2, 2]

Named after the Dutch flag — three colors (red/white/blue = 0/1/2).

Core idea: Three pointers — low, mid, high
  [0..low-1]   → all 0s (red)
  [low..mid-1] → all 1s (white)  ← mid is current
  [high+1..n-1]→ all 2s (blue)

Time: O(n), Space: O(1)
"""

# ============================================
# BRUTE FORCE
# Time: O(n log n), Space: O(1)
# ============================================

def sort_colors_brute(nums):
    nums.sort()
    return nums


# ============================================
# TWO-PASS (count and fill)
# Time: O(n), Space: O(1) — but 2 passes
# ============================================

def sort_colors_count(nums):
    count = [0, 0, 0]
    for n in nums:
        count[n] += 1
    i = 0
    for val in range(3):
        for _ in range(count[val]):
            nums[i] = val
            i += 1
    return nums


# ============================================
# DUTCH NATIONAL FLAG (single pass)
# Time: O(n), Space: O(1)
# ============================================

def sort_colors(nums):
    """
    Three pointers:
      low  = next position for 0
      mid  = current element being examined
      high = next position for 2 (from right)

    Cases:
      nums[mid] == 0 → swap(low, mid), low++, mid++
      nums[mid] == 1 → mid++ (already in place)
      nums[mid] == 2 → swap(mid, high), high-- (mid stays — need to re-examine)

    Time: O(n), Space: O(1)
    """
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:   # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
            # mid nahi badhate — swapped element check karna hai

    return nums


# ============================================
# TRACE
# ============================================

print("--- Dutch National Flag Trace: [2,0,2,1,1,0] ---")
nums = [2, 0, 2, 1, 1, 0]
arr = list(nums)
low = mid = 0
high = len(arr) - 1
print(f"  Initial: {arr}, low={low}, mid={mid}, high={high}")

while mid <= high:
    print(f"  mid={mid} ({arr[mid]}), low={low}, high={high}", end="")
    if arr[mid] == 0:
        arr[low], arr[mid] = arr[mid], arr[low]
        print(f" → swap(low={low},mid={mid}), low++, mid++  → {arr}")
        low += 1; mid += 1
    elif arr[mid] == 1:
        print(f" → 1 in place, mid++")
        mid += 1
    else:
        arr[mid], arr[high] = arr[high], arr[mid]
        print(f" → swap(mid={mid},high={high}), high--  → {arr}")
        high -= 1

print(f"  Sorted: {arr}")


# ============================================
# TESTS
# ============================================

print("\n--- Dutch National Flag ---")
print(sort_colors([2, 0, 2, 1, 1, 0]))   # [0,0,1,1,2,2]
print(sort_colors([2, 0, 1]))             # [0,1,2]
print(sort_colors([0]))                   # [0]
print(sort_colors([1, 2, 0]))             # [0,1,2]
