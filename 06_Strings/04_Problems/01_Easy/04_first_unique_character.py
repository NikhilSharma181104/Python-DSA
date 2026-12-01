"""
First Unique Character in a String
LeetCode 387 — https://leetcode.com/problems/first-unique-character-in-a-string/

Problem:
Pehle non-repeating character ka index return karo.

Input: s = "leetcode"
Output: 0

Input: s = "aabb"
Output: -1
"""

def first_uniq_char(s):
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1
    for i, ch in enumerate(s):
        if freq[ord(ch) - ord('a')] == 1:
            return i
    return -1

print("--- First Unique Character ---")
print(first_uniq_char("leetcode"))     # 0
print(first_uniq_char("loveleetcode")) # 2
print(first_uniq_char("aabb"))         # -1
