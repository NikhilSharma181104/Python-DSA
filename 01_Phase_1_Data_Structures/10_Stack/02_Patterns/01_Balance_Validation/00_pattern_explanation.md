# Pattern 2: Balance Validation

## What is it?

Opening brackets ko stack mein push karo.
Closing bracket aane pe:

- Stack empty? → invalid
- Top match nahi karta? → invalid
- Match karta hai? → pop karo

End mein stack empty hona chahiye — tab hi balanced hai.

```
s = "( [ { } ] )"

  ch='(' → push '('       stack=['(']
  ch='[' → push '['       stack=['(', '[']
  ch='{' → push '{'       stack=['(', '[', '{']
  ch='}' → top='{', match → pop    stack=['(', '[']
  ch=']' → top='[', match → pop    stack=['(']
  ch=')' → top='(', match → pop    stack=[]

  Stack empty → BALANCED ✅

s = "( ] )"

  ch='(' → push '('       stack=['(']
  ch=']' → top='(', NO MATCH → INVALID ❌
```

---

## When to Use?

- "Balanced parentheses check karo"
- "Minimum brackets remove karo to make valid"
- "Score of parentheses"
- "Generate all valid bracket combinations"
- "Validate any nested structure (XML, JSON)"

---

## Template

```python
def is_valid(s):
    mapping = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '({[':
            stack.append(ch)
        else:
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
    return not stack   # True only if stack empty
```

---

## Time & Space

- Time: O(n) — single pass through string
- Space: O(n) — stack holds at most n/2 elements

---

## Problems in This Folder

| File                               | Problem                                | Difficulty |
| ---------------------------------- | -------------------------------------- | ---------- |
| `01_valid_parentheses.py`          | Valid Parentheses (LC 20)              | Easy       |
| `02_minimum_remove_parentheses.py` | Minimum Remove to Make Valid (LC 1249) | Medium     |
