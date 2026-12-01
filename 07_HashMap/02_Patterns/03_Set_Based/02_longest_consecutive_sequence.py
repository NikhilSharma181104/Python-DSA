"""
Longest Consecutive Sequence
LeetCode 128 — https://leetcode.com/problems/longest-consecutive-sequence/

Problem:
Unsorted array mein sabse lamba consecutive sequence ka length dhundo.
O(n) time mein solve karo.

Input: nums = [100,4,200,1,3,2]
Output: 4 → [1,2,3,4]

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9 → [0,1,2,3,4,5,6,7,8]
"""

# ============================================
# APPROACH: HashSet + Smart Start Detection
# Time: O(n), Space: O(n)
# ============================================

"""
Key Insight:
- Sirf sequence ke START se count karo
- Start = wo number jiska (num-1) set mein nahi hai
- Agar (num-1) set mein hai → yeh start nahi hai, skip karo

nums = [100, 4, 200, 1, 3, 2]
num_set = {100, 4, 200, 1, 3, 2}

num=100: 99 not in set → START! count: 100→ stop (101 not in set) → length=1
num=4:   3 in set → NOT start, skip
num=200: 199 not in set → START! count: 200→ stop → length=1
num=1:   0 not in set → START! count: 1→2→3→4→ stop (5 not in set) → length=4 ✓
num=3:   2 in set → NOT start, skip
num=2:   1 in set → NOT start, skip

Max length = 4
"""

def longest_consecutive(nums):
    if not nums:
        return 0

    num_set = set(nums)
    max_length = 0

    for num in num_set:
        # Sirf sequence ke start se count karo
        if num - 1 not in num_set:
            current = num
            length = 1

            while current + 1 in num_set:
                current += 1
                length += 1

            max_length = max(max_length, length)

    return max_length

# ============================================
# TEST
# ============================================

print("--- Longest Consecutive Sequence ---")
tests = [
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([1], 1),
    ([], 0),
    ([1, 2, 0, 1], 3),
]

for nums, expected in tests:
    result = longest_consecutive(nums)
    status = "✓" if result == expected else "✗"
    print(f"{status} {nums} → {result} (expected:{expected})")
