"""
Valid Anagram
LeetCode 242 — https://leetcode.com/problems/valid-anagram/

Problem:
Do strings anagram hain ya nahi.

Input: s = "anagram", t = "nagaram"
Output: True

Input: s = "rat", t = "car"
Output: False
"""

def is_anagram(s, t):
    if len(s) != len(t):
        return False
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1
    for ch in t:
        freq[ord(ch) - ord('a')] -= 1
    return all(f == 0 for f in freq)

print("--- Valid Anagram ---")
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("listen", "silent"))    # True
