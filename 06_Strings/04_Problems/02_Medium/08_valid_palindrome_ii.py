"""
Valid Palindrome II
LeetCode 680 — https://leetcode.com/problems/valid-palindrome-ii/

Input:  "abca"
Output: True  (remove 'c')

Input:  "abc"
Output: False
"""

def valid_palindrome(s):
    def is_pal(l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return is_pal(l + 1, r) or is_pal(l, r - 1)
        l += 1
        r -= 1
    return True


print("--- Valid Palindrome II ---")
print(valid_palindrome("aba"))    # True
print(valid_palindrome("abca"))   # True
print(valid_palindrome("abc"))    # False
print(valid_palindrome("deeee"))  # True
