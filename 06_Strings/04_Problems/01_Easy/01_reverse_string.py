"""
Reverse String
LeetCode 344 — https://leetcode.com/problems/reverse-string/

Problem:
Character array ko in-place reverse karo.

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
"""

# ============================================
# APPROACH: Two Pointers
# Time: O(n), Space: O(1)
# ============================================

def reverse_string(s):
    l, r = 0, len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1

# ============================================
# TEST
# ============================================

print("--- Reverse String ---")
s = ["h", "e", "l", "l", "o"]
print("Before:", s)
reverse_string(s)
print("After:", s)   # ["o","l","l","e","h"]

s2 = ["H", "a", "n", "n", "a", "h"]
reverse_string(s2)
print("After:", s2)  # ["h","a","n","n","a","H"]
