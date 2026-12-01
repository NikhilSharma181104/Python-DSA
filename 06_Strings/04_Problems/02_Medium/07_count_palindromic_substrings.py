"""
Palindromic Substrings
LeetCode 647 — https://leetcode.com/problems/palindromic-substrings/

Input:  "abc"
Output: 3

Input:  "aaa"
Output: 6
"""

def count_substrings(s):
    count = 0

    def expand(l, r):
        nonlocal count
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1

    for i in range(len(s)):
        expand(i, i)       # odd
        expand(i, i + 1)   # even

    return count


print("--- Palindromic Substrings ---")
print(count_substrings("abc"))     # 3
print(count_substrings("aaa"))     # 6
print(count_substrings("racecar")) # 10
