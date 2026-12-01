"""
Problem: Single Number II
Number: LeetCode #137
Link: https://leetcode.com/problems/single-number-ii/
Difficulty: Medium
Companies: Google, Amazon, Microsoft
Pattern: Bit Manipulation

Every element appears exactly 3 times except one. Find that one. O(1) space.

Test Cases:
1. [2,2,3,2]              -> 3
2. [0,1,0,1,0,1,99]       -> 99
3. [43,16,43,43,16,16,7]  -> 7
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# For each element, count occurrences — return the one with count != 3
# ============================================================
def single_number_ii_brute(arr):
    for num in set(arr):
        if arr.count(num) != 3:
            return num

# ============================================================
# BETTER — HashMap
# Time: O(n) | Space: O(n)
# Improvement: count frequencies in one pass, return element with count 1.
# ============================================================
def single_number_ii_hash(arr):
    from collections import Counter
    freq = Counter(arr)
    for num, cnt in freq.items():
        if cnt == 1:
            return num

# ============================================================
# BETTER — Bit Count % 3
# Time: O(32n) = O(n) | Space: O(1)
# Improvement: for each of 32 bit positions, count total set bits.
# count % 3 gives the bit of the unique number. No extra space.
# ============================================================
def single_number_ii_bit_count(arr):
    result = 0
    for bit in range(32):
        bit_sum = sum((num >> bit) & 1 for num in arr)
        if bit_sum % 3 != 0:
            result |= (1 << bit)
    if result >= 2**31:
        result -= 2**32
    return result

# ============================================================
# OPTIMAL — State Machine (ones & twos)
# Time: O(n) | Space: O(1)
# Improvement: ones/twos act as a 2-bit counter per bit position (mod 3).
# When a bit appears 3 times it's cleared from both. Single pass.
# ============================================================
def single_number_ii(arr):
    ones = twos = 0
    for num in arr:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones


print(single_number_ii([2,2,3,2]))              # 3
print(single_number_ii([0,1,0,1,0,1,99]))       # 99
print(single_number_ii([43,16,43,43,16,16,7]))  # 7
