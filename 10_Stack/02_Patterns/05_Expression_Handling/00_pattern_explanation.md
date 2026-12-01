# Pattern 3: Expression Evaluation

## What is it?

Mathematical expressions ko stack se evaluate karo.

```
Reverse Polish Notation (RPN / Postfix):
  ["2", "3", "+", "4", "*"]

  Read "2" → push 2          stack=[2]
  Read "3" → push 3          stack=[2, 3]
  Read "+" → pop 3,2 → 2+3=5 → push 5   stack=[5]
  Read "4" → push 4          stack=[5, 4]
  Read "*" → pop 4,5 → 5*4=20 → push 20 stack=[20]

  Result: 20  (which is (2+3)*4)
```

---

## When to Use?

- "Evaluate Reverse Polish Notation"
- "Basic Calculator (infix with +, -, parentheses)"
- "Decode string (k[encoded_string])"
- "Expression parsing"

---

## RPN Template

```python
def eval_rpn(tokens):
    stack = []
    for token in tokens:
        if token in {'+', '-', '*', '/'}:
            b, a = stack.pop(), stack.pop()   # b popped first!
            if token == '+': stack.append(a + b)
            if token == '-': stack.append(a - b)
            if token == '*': stack.append(a * b)
            if token == '/': stack.append(int(a / b))   # truncate toward zero
        else:
            stack.append(int(token))
    return stack[0]
```

## Basic Calculator Template (infix + parentheses)

```python
def calculate(s):
    stack = []
    num = 0
    sign = 1      # +1 ya -1
    result = 0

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
```

---

## Time & Space

- Time: O(n)
- Space: O(n)

---

## Problems in This Folder

| File                     | Problem                                   | Difficulty |
| ------------------------ | ----------------------------------------- | ---------- |
| `01_evaluate_rpn.py`     | Evaluate Reverse Polish Notation (LC 150) | Medium     |
| `02_basic_calculator.py` | Basic Calculator (LC 224)                 | Hard       |
