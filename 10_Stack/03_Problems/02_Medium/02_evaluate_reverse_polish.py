"""
Evaluate Reverse Polish Notation
LeetCode 150 — https://leetcode.com/problems/evaluate-reverse-polish-notation/

Input:  ["2","1","+","3","*"]   → 9
Input:  ["4","13","5","/","+"]  → 6
"""

def eval_rpn(tokens):
    stack = []
    for token in tokens:
        if token in {'+', '-', '*', '/'}:
            b, a = stack.pop(), stack.pop()
            if token == '+': stack.append(a + b)
            elif token == '-': stack.append(a - b)
            elif token == '*': stack.append(a * b)
            elif token == '/': stack.append(int(a / b))
        else:
            stack.append(int(token))
    return stack[0]

print("--- Evaluate RPN ---")
print(eval_rpn(["2","1","+","3","*"]))                             # 9
print(eval_rpn(["4","13","5","/","+"]))                           # 6
print(eval_rpn(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))  # 22
