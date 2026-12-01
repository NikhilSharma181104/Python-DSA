"""
Problem: Majority Element II
Number: LeetCode #229
Link: https://leetcode.com/problems/majority-element-ii/
Difficulty: Medium
Companies: Amazon, Google, Microsoft
Pattern: Boyer-Moore Voting (Extended)

Find all elements appearing more than n/3 times. At most 2 such elements exist.

Test Cases:
1. [3,2,3]                -> [3]
2. [1,1,1,3,3,2,2,2]      -> [1,2]
3. [1]                    -> [1]
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Count occurrences of each element, collect those > n/3
# ============================================================
def majority_element_n3_brute(arr):
    n = len(arr)
    result = []
    for num in set(arr):
        if arr.count(num) > n // 3 and num not in result:
            result.append(num)
    return result

# ============================================================
# BETTER — HashMap
# Time: O(n) | Space: O(n)
# Improvement: count frequencies in one pass, filter > n/3.
# ============================================================
def majority_element_n3_hash(arr):
    from collections import Counter
    n = len(arr)
    freq = Counter(arr)
    return [num for num, cnt in freq.items() if cnt > n // 3]

# ============================================================
# OPTIMAL — Extended Boyer-Moore Voting
# Time: O(n) | Space: O(1)
# Improvement: at most 2 elements can appear > n/3 times (pigeonhole).
# Maintain 2 candidates and cancel in triples.
# Phase 2 verifies both candidates.
# ============================================================
def majority_element_n3(arr):
    candidate1 = candidate2 = None
    count1 = count2 = 0

    for num in arr:
        if num == candidate1:
            count1 += 1
        elif num == candidate2:
            count2 += 1
        elif count1 == 0:
            candidate1, count1 = num, 1
        elif count2 == 0:
            candidate2, count2 = num, 1
        else:
            count1 -= 1
            count2 -= 1

    result = []
    for c in [candidate1, candidate2]:
        if c is not None and arr.count(c) > len(arr) // 3:
            result.append(c)
    return result


print(majority_element_n3([3, 2, 3]))                # [3]
print(majority_element_n3([1, 1, 1, 3, 3, 2, 2, 2])) # [1, 2]
print(majority_element_n3([1]))                       # [1]
