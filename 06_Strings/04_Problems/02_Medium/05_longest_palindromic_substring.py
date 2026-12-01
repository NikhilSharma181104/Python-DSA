"""
Longest Palindromic Substring
LeetCode 5 — https://leetcode.com/problems/longest-palindromic-substring/

Problem:
Sabse lamba palindromic substring dhundo.

Input: s = "babad"
Output: "bab" (ya "aba" bhi valid hai)

Input: s = "cbbd"
Output: "bb"
"""

# ============================================
# APPROACH: Expand Around Center
# Time: O(n²), Space: O(1)
# ============================================

"""
Idea:
- Har character (aur har pair) ko center maano
- Dono taraf expand karo jab tak palindrome rahe
- Max length track karo

"b a b a d"
  ↑
  center = 'a' (index 1)
  expand: b == b → palindrome "bab"
  expand: out of bounds → stop

"b b" (even length)
  ↑↑
  center between index 0 and 1
  b == b → palindrome "bb"
  expand: out of bounds → stop
"""

def longest_palindrome(s):
    if not s:
        return ""

    start, max_len = 0, 1

    def expand(l, r):
        nonlocal start, max_len
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if r - l + 1 > max_len:
                start = l
                max_len = r - l + 1
            l -= 1
            r += 1

    for i in range(len(s)):
        expand(i, i)       # Odd length palindrome
        expand(i, i + 1)   # Even length palindrome

    return s[start:start + max_len]

print("--- Longest Palindromic Substring ---")
print(longest_palindrome("babad"))   # "bab" or "aba"
print(longest_palindrome("cbbd"))    # "bb"
print(longest_palindrome("a"))       # "a"
print(longest_palindrome("racecar")) # "racecar"
print(longest_palindrome("abacaba")) # "abacaba"
