"""
Intersection and Union of Arrays
Set operations use karke common/all elements dhundo

LeetCode 349 — Intersection of Two Arrays
LeetCode 350 — Intersection of Two Arrays II
"""

# ============================================
# INTERSECTION — common elements (unique)
# LeetCode 349
# Time: O(n + m), Space: O(min(n, m))
# ============================================

def intersection(nums1, nums2):
    """
    Input: nums1 = [1,2,2,1], nums2 = [2,2]
    Output: [2]
    """
    return list(set(nums1) & set(nums2))

# ============================================
# INTERSECTION WITH DUPLICATES
# LeetCode 350
# Time: O(n + m), Space: O(min(n, m))
# ============================================

from collections import Counter

def intersect(nums1, nums2):
    """
    Input: nums1 = [1,2,2,1], nums2 = [2,2]
    Output: [2,2]  ← duplicates count karo
    """
    freq1 = Counter(nums1)
    result = []
    for num in nums2:
        if freq1.get(num, 0) > 0:
            result.append(num)
            freq1[num] -= 1
    return result

# ============================================
# UNION — all unique elements
# Time: O(n + m), Space: O(n + m)
# ============================================

def union(nums1, nums2):
    """
    Input: nums1 = [1,2,3], nums2 = [2,3,4]
    Output: [1,2,3,4]
    """
    return list(set(nums1) | set(nums2))

# ============================================
# DIFFERENCE — nums1 mein hai but nums2 mein nahi
# Time: O(n + m), Space: O(n)
# ============================================

def difference(nums1, nums2):
    """
    Input: nums1 = [1,2,3,4], nums2 = [2,4]
    Output: [1,3]
    """
    return list(set(nums1) - set(nums2))

# ============================================
# TEST
# ============================================

print("--- Intersection (unique) ---")
print(intersection([1, 2, 2, 1], [2, 2]))       # [2]
print(intersection([4, 9, 5], [9, 4, 9, 8, 4])) # [9, 4]

print("\n--- Intersection (with duplicates) ---")
print(intersect([1, 2, 2, 1], [2, 2]))           # [2, 2]
print(intersect([4, 9, 5], [9, 4, 9, 8, 4]))     # [9, 4]

print("\n--- Union ---")
print(union([1, 2, 3], [2, 3, 4]))               # [1, 2, 3, 4]

print("\n--- Difference ---")
print(difference([1, 2, 3, 4], [2, 4]))          # [1, 3]
