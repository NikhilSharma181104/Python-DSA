"""
Evaluate Reverse Polish Notation
LeetCode 150 — https://leetcode.com/problems/evaluate-reverse-polish-notation/

Postfix expression evaluate karo.

Input:  ["2","1","+","3","*"]
Output: 9  ((2+1)*3)

Input:  ["4","13","5","/","+"]
Output: 6  (4+(13/5))

Input:  ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22

Rules:
- Operators: +, -, *, /
- Division truncates toward zero (not floor)

Approach: Stack — operands push karo, operator pe pop 2 aur result push karo

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def eval_rpn(tokens):
    """
    Har token ke liye:
      - Number → push onto stack
      - Operator → pop 2 operands, apply, push result

    IMPORTANT: pop order matters!
      b = stack.pop()   ← second operand (popped first)
      a = stack.pop()   ← first operand  (popped second)
      result = a OP b   ← a-b, not b-a (order matters for - and /)

    Time: O(n), Space: O(n)
    """
    stack = []
    operators = {'+', '-', '*', '/'}

    for token in tokens:
        if token in operators:
            b = stack.pop()   # second operand
            a = stack.pop()   # first operand

            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                # Truncate toward zero (not floor division)
                stack.append(int(a / b))
        else:
            stack.append(int(token))

    return stack[0]


# ============================================
# TRACE
# ============================================

print("--- Trace: ['2','1','+','3','*'] → (2+1)*3 = 9 ---")
tokens = ["2", "1", "+", "3", "*"]
stack = []
for token in tokens:
    if token in {'+', '-', '*', '/'}:
        b, a = stack.pop(), stack.pop()
        if token == '+': res = a + b
        elif token == '-': res = a - b
        elif token == '*': res = a * b
        else: res = int(a / b)
        stack.append(res)
        print(f"  '{token}': a={a}, b={b} → {a}{token}{b}={res}, stack={stack}")
    else:
        stack.append(int(token))
        print(f"  '{token}': push {token}, stack={stack}")
print(f"  Result: {stack[0]}")


# ============================================
# TESTS
# ============================================

print("\n--- Evaluate RPN ---")
print(eval_rpn(["2", "1", "+", "3", "*"]))                             # 9
print(eval_rpn(["4", "13", "5", "/", "+"]))                           # 6
print(eval_rpn(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))  # 22
print(eval_rpn(["3", "-4", "+"]))                                      # -1  (negative numbers)
print(eval_rpn(["6", "3", "/"]))                                       # 2
print(eval_rpn(["7", "2", "/"]))                                       # 3  (truncate, not floor)
print(eval_rpn(["-7", "2", "/"]))                                      # -3 (truncate toward zero)
