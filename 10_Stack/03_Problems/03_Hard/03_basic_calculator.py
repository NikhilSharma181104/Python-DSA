"""
Basic Calculator
LeetCode 224 — https://leetcode.com/problems/basic-calculator/

Evaluate expression with +, -, (, ).

Input:  "1 + 1"             → 2
Input:  " 2-1 + 2 "         → 3
Input:  "(1+(4+5+2)-3)+(6+8)" → 23

Time: O(n), Space: O(n)
"""

def calculate(s):
    """
    sign tracking + stack for parentheses.
    '(' pe current state push karo.
    ')' pe saved state se combine karo.
    """
    stack = []
    result = 0
    num = 0
    sign = 1

    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == '+':
            result += sign * num
            num = 0
            sign = 1
        elif ch == '-':
            result += sign * num
            num = 0
            sign = -1
        elif ch == '(':
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif ch == ')':
            result += sign * num
            num = 0
            result *= stack.pop()   # sign before '('
            result += stack.pop()   # result before '('

    return result + sign * num

print("--- Basic Calculator ---")
print(calculate("1 + 1"))                    # 2
print(calculate(" 2-1 + 2 "))               # 3
print(calculate("(1+(4+5+2)-3)+(6+8)"))     # 23
print(calculate("-(2 + 3)"))                # -5
print(calculate("2-(3-(4+5))"))             # 8
