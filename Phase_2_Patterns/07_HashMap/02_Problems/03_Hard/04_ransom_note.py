"""
Ransom Note
LeetCode 383 — https://leetcode.com/problems/ransom-note/

Given two strings ransomNote and magazine, return true if ransomNote
can be constructed by using the letters from magazine.
Each letter in magazine can only be used once.

Input:  ransomNote = "a", magazine = "b"
Output: False

Input:  ransomNote = "aa", magazine = "ab"
Output: False

Input:  ransomNote = "aa", magazine = "aab"
Output: True

Approach: Frequency HashMap
- magazine ke chars ki frequency count karo
- ransomNote ke har char ke liye frequency check karo

Time: O(n + m)
Space: O(1) — at most 26 lowercase letters
"""

from collections import Counter

# ============================================
# SOLUTION
# ============================================

def can_construct(ransomNote, magazine):
    """
    magazine ki frequency map banao.
    ransomNote ke har char ke liye:
      - agar available → use karo (count -1)
      - agar nahi → False return karo

    Time: O(n + m)
    Space: O(1) — 26 letters max
    """
    mag_count = Counter(magazine)

    for ch in ransomNote:
        if mag_count.get(ch, 0) == 0:
            return False
        mag_count[ch] -= 1

    return True


# ============================================
# ONE-LINER using Counter subtraction
# ============================================

def can_construct_v2(ransomNote, magazine):
    """
    Counter subtraction:
    Counter("aab") - Counter("aa") = Counter({'b': 1})
    Counter("aa") - Counter("aab") = Counter() (empty = all satisfied)

    If (ransomNote_count - magazine_count) is empty → True
    """
    return not (Counter(ransomNote) - Counter(magazine))


# ============================================
# TESTS
# ============================================

print("--- Ransom Note ---")
print(can_construct("a", "b"))      # False
print(can_construct("aa", "ab"))    # False
print(can_construct("aa", "aab"))   # True

print("\n--- One-liner ---")
print(can_construct_v2("a", "b"))   # False
print(can_construct_v2("aa", "ab")) # False
print(can_construct_v2("aa", "aab"))# True
