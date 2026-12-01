"""
Basic Calculator
LeetCode 224 — https://leetcode.com/problems/basic-calculator/

Evaluate an expression with +, -, (, ).
No *, / in this problem (that's Calculator II).

Input:  "1 + 1"        → 2
Input:  " 2-1 + 2 "    → 3
Input:  "(1+(4+5+2)-3)+(6+8)" → 23

Approach: Stack + sign tracking

Key insight:
  - Har number ka sign track karo (+1 ya -1)
  - '(' pe current result aur sign stack pe push karo
  - ')' pe result combine karo with saved result aur sign

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def calculate(s):
    """
    Variables:
      result = current computed value
      num    = current number being parsed (multi-digit support)
      sign   = +1 ya -1 (current sign)
      stack  = (result, sign) pairs for parentheses

    On '(': current state stack pe push karo, reset karo
    On ')': current result, saved result aur sign se combine karo

    Time: O(n), Space: O(n)
    """
    stack = []
    result = 0
    num = 0
    sign = 1   # +1 for positive, -1 for negative

    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)   # multi-digit number build karo

        elif ch == '+':
            result += sign * num
            num = 0
            sign = 1

        elif ch == '-':
            result += sign * num
            num = 0
            sign = -1

        elif ch == '(':
            # Current state save karo
            stack.append(result)
            stack.append(sign)
            # Reset for sub-expression
            result = 0
            sign = 1

        elif ch == ')':
            result += sign * num
            num = 0
            result *= stack.pop()   # sign before '('
            result += stack.pop()   # result before '('

        # spaces ignore hote hain (ch == ' ')

    return result + sign * num   # last number add karo


# ============================================
# TRACE
# ============================================

print("--- Trace: '(1+(4+5+2)-3)+(6+8)' ---")
s = "(1+(4+5+2)-3)+(6+8)"
stack = []
result = 0
num = 0
sign = 1
for ch in s:
    if ch.isdigit():
        num = num * 10 + int(ch)
        print(f"  '{ch}' → num={num}")
    elif ch == '+':
        result += sign * num
        print(f"  '+' → result={result}, sign=+1, num reset")
        num = 0; sign = 1
    elif ch == '-':
        result += sign * num
        print(f"  '-' → result={result}, sign=-1, num reset")
        num = 0; sign = -1
    elif ch == '(':
        stack.append(result); stack.append(sign)
        print(f"  '(' → push result={result},sign={sign} | stack={stack}")
        result = 0; sign = 1
    elif ch == ')':
        result += sign * num
        num = 0
        s_sign = stack.pop()
        s_result = stack.pop()
        result = result * s_sign + s_result
        print(f"  ')' → result={result}, stack={stack}")
final = result + sign * num
print(f"  Final: {final}")


# ============================================
# TESTS
# ============================================

print("\n--- Basic Calculator ---")
print(calculate("1 + 1"))                  # 2
print(calculate(" 2-1 + 2 "))             # 3
print(calculate("(1+(4+5+2)-3)+(6+8)"))  # 23
print(calculate("-(2 + 3)"))              # -5
print(calculate("1-(     -2)"))           # 3
