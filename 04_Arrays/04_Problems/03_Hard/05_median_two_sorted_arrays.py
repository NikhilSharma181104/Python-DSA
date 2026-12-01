"""
Problem: Median of Two Sorted Arrays
Number: LeetCode #4
Link: https://leetcode.com/problems/median-of-two-sorted-arrays/
Difficulty: Hard
Companies: Google, Amazon, Microsoft, Apple, Facebook
Pattern: Binary Search (Partition)

Test Cases:
1. nums1=[1,3], nums2=[2]    -> 2.0
2. nums1=[1,2], nums2=[3,4]  -> 2.5
3. nums1=[0,0], nums2=[0,0]  -> 0.0
"""

# ============================================================
# BRUTE FORCE — Merge + Find Median
# Time: O(n + m) | Space: O(n + m)
# Merge both arrays, pick middle element(s)
# ============================================================
def find_median_merge(nums1, nums2):
    merged = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i]); i += 1
        else:
            merged.append(nums2[j]); j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    n = len(merged)
    if n % 2 == 1:
        return float(merged[n // 2])
    return (merged[n//2 - 1] + merged[n//2]) / 2.0

# ============================================================
# BETTER — Two Pointers without full merge
# Time: O(n + m) | Space: O(1)
# Improvement: don't store merged array. Use two pointers to walk
# to the median position. Still O(n+m) but O(1) space.
# ============================================================
def find_median_two_pointers(nums1, nums2):
    total = len(nums1) + len(nums2)
    mid = total // 2
    i = j = prev = curr = 0

    for step in range(mid + 1):
        prev = curr
        if i < len(nums1) and (j >= len(nums2) or nums1[i] <= nums2[j]):
            curr = nums1[i]; i += 1
        else:
            curr = nums2[j]; j += 1

    if total % 2 == 1:
        return float(curr)
    return (prev + curr) / 2.0

# ============================================================
# OPTIMAL — Binary Search on Partition
# Time: O(log(min(n,m))) | Space: O(1)
# Improvement: binary search on the partition of the smaller array.
# Find a cut in both arrays such that all left-half elements <= all right-half.
# Median derived from boundary values. Logarithmic — much faster.
# ============================================================
def find_median_sorted_arrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    n1, n2 = len(nums1), len(nums2)
    half = (n1 + n2) // 2
    left, right = 0, n1

    while left <= right:
        p1 = (left + right) // 2
        p2 = half - p1

        max_left1  = nums1[p1-1] if p1 > 0  else float('-inf')
        min_right1 = nums1[p1]   if p1 < n1 else float('inf')
        max_left2  = nums2[p2-1] if p2 > 0  else float('-inf')
        min_right2 = nums2[p2]   if p2 < n2 else float('inf')

        if max_left1 <= min_right2 and max_left2 <= min_right1:
            if (n1 + n2) % 2 == 1:
                return float(min(min_right1, min_right2))
            return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
        elif max_left1 > min_right2:
            right = p1 - 1
        else:
            left = p1 + 1

    return -1.0


print(find_median_sorted_arrays([1,3], [2]))      # 2.0
print(find_median_sorted_arrays([1,2], [3,4]))    # 2.5
print(find_median_sorted_arrays([0,0], [0,0]))    # 0.0
