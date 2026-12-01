"""
Sort Array by Frequency
LeetCode 1636 — https://leetcode.com/problems/sort-array-by-increasing-frequency/

Problem:
Array ko frequency ke hisaab se sort karo.
Same frequency wale elements ko descending order mein rakho.

Input: nums = [1,1,2,2,2,3]
Output: [3,1,1,2,2,2]
(3 appears 1 time, 1 appears 2 times, 2 appears 3 times)

Input: nums = [2,3,1,3,2]
Output: [1,3,3,2,2]
"""

from collections import Counter

def frequency_sort(nums):
    """
    Time: O(n log n), Space: O(n)

    Sort key:
    - Primary: frequency ascending (kam frequency pehle)
    - Secondary: value descending (same frequency mein bada value pehle)
    """
    freq = Counter(nums)
    # Sort by (frequency asc, value desc)
    return sorted(nums, key=lambda x: (freq[x], -x))

# ============================================
# VARIATION: Sort by frequency descending
# ============================================

def frequency_sort_desc(nums):
    """
    Zyada frequent elements pehle
    Same frequency mein: ascending order
    """
    freq = Counter(nums)
    return sorted(nums, key=lambda x: (-freq[x], x))

# ============================================
# TEST
# ============================================

print("--- Sort by Frequency ---")
print(frequency_sort([1, 1, 2, 2, 2, 3]))    # [3,1,1,2,2,2]
print(frequency_sort([2, 3, 1, 3, 2]))        # [1,3,3,2,2]
print(frequency_sort([-1, 1, -6, 4, 5, -6, 1, 4, 1]))  # [-1,5,4,4,-6,-6,1,1,1]

print("\n--- Sort by Frequency Descending ---")
print(frequency_sort_desc([1, 1, 2, 2, 2, 3]))  # [2,2,2,1,1,3]
