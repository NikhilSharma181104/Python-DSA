"""
Isomorphic Strings
LeetCode 205 — https://leetcode.com/problems/isomorphic-strings/

Problem:
Do strings isomorphic hain ya nahi.

Input: s = "egg", t = "add"
Output: True

Input: s = "foo", t = "bar"
Output: False
"""

def is_isomorphic(s, t):
    s_to_t = {}
    t_to_s = {}
    for cs, ct in zip(s, t):
        if cs in s_to_t:
            if s_to_t[cs] != ct:
                return False
        else:
            s_to_t[cs] = ct
        if ct in t_to_s:
            if t_to_s[ct] != cs:
                return False
        else:
            t_to_s[ct] = cs
    return True

print("--- Isomorphic Strings ---")
print(is_isomorphic("egg", "add"))    # True
print(is_isomorphic("foo", "bar"))    # False
print(is_isomorphic("paper", "title")) # True
