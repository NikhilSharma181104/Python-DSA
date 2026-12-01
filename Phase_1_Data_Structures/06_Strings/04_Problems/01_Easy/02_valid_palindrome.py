"""
Valid Palindrome
LeetCode 125 — https://leetcode.com/problems/valid-palindrome/

Problem:
Alphanumeric characters consider karo, case ignore karo.
Check karo palindrome hai ya nahi.

Input: s = "A man, a plan, a canal: Panama"
Output: True

Input: s = "race a car"
Output: False
"""

def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True

print("--- Valid Palindrome ---")
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_palindrome("race a car"))                      # False
print(is_palindrome(" "))                               # True
