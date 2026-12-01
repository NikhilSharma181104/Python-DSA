"""
Valid Parentheses
LeetCode 20 — https://leetcode.com/problems/valid-parentheses/

Input:  "()"       → True
Input:  "()[]{}"   → True
Input:  "(]"       → False
Input:  "([)]"     → False
Input:  "{[]}"     → True

Approach: Stack — push open, pop+match on close

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def is_valid(s):
    """
    Opening brackets → push onto stack.
    Closing bracket:
      - Stack empty?     → invalid (no matching open)
      - Top doesn't match? → invalid
      - Matches?          → pop

    End: stack empty → valid (all matched)

    Time: O(n), Space: O(n)
    """
    mapping = {')': '(', ']': '[', '}': '{'}
    stack = []

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:
            # Closing bracket
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()

    return not stack   # True only if all brackets matched


# ============================================
# TRACE
# ============================================

print("--- Trace: '({[]})' ---")
s = "({[]})"
mapping = {')': '(', ']': '[', '}': '{'}
stack = []
for ch in s:
    if ch in '([{':
        stack.append(ch)
        print(f"  '{ch}' → push, stack={stack}")
    else:
        if not stack or stack[-1] != mapping[ch]:
            print(f"  '{ch}' → INVALID (top={stack[-1] if stack else 'empty'})")
        else:
            top = stack.pop()
            print(f"  '{ch}' → matched with '{top}', stack={stack}")
print(f"  Stack empty: {not stack} → {'VALID' if not stack else 'INVALID'}")


# ============================================
# TESTS
# ============================================

print("\n--- Valid Parentheses ---")
print(is_valid("()"))         # True
print(is_valid("()[]{}"))     # True
print(is_valid("(]"))         # False
print(is_valid("([)]"))       # False
print(is_valid("{[]}"))       # True
print(is_valid(""))           # True (empty = valid)
print(is_valid("]"))          # False (no matching open)
print(is_valid("(((("))       # False (unmatched open)
