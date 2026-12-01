"""
Valid Anagram
LeetCode 242 — https://leetcode.com/problems/valid-anagram/

Input: s = "anagram", t = "nagaram"
Output: True
"""

from collections import Counter

def is_anagram(s, t):
    return Counter(s) == Counter(t)

print("--- Valid Anagram ---")
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
