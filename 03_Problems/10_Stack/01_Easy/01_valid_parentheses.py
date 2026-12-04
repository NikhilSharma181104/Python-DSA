"""
Valid Parentheses
LeetCode 20 — https://leetcode.com/problems/valid-parentheses/

Input:  "()"     → True
Input:  "()[]{}" → True
Input:  "(]"     → False
"""

def is_valid(s):
    mapping = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
    return not stack

print("--- Valid Parentheses ---")
print(is_valid("()"))       # True
print(is_valid("()[]{}"))   # True
print(is_valid("(]"))       # False
print(is_valid("([)]"))     # False
print(is_valid("{[]}"))     # True
