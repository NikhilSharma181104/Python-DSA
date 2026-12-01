"""
Minimum Remove to Make Valid Parentheses
LeetCode 1249 — https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/

Remove minimum number of parentheses to make string valid.

Input:  "lee(t(c)o)de)"
Output: "lee(t(c)o)de"

Input:  "a)b(c)d"
Output: "ab(c)d"

Input:  "))(("
Output: ""

Approach: Stack stores indices of unmatched '('
Then remove all unmatched indices.

Time: O(n)
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

def min_remove_to_make_valid(s):
    """
    Pass 1: Stack mein unmatched '(' ke indices store karo.
            ')' mile aur stack empty → invalid, mark for removal.
    Pass 2: Stack mein bache indices → unmatched '(' → mark for removal.
    Pass 3: Marked indices skip karke result build karo.

    Time: O(n), Space: O(n)
    """
    stack = []           # indices of unmatched '('
    to_remove = set()    # indices to remove

    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)        # unmatched '(' ka index
        elif ch == ')':
            if stack:
                stack.pop()        # matched! '(' remove from stack
            else:
                to_remove.add(i)   # unmatched ')'

    # Stack mein bache = unmatched '('
    to_remove.update(stack)

    # Build result skipping marked indices
    return "".join(ch for i, ch in enumerate(s) if i not in to_remove)


# ============================================
# TRACE
# ============================================

print("--- Trace: 'lee(t(c)o)de)' ---")
s = "lee(t(c)o)de)"
stack = []
to_remove = set()

for i, ch in enumerate(s):
    if ch == '(':
        stack.append(i)
        print(f"  i={i} '{ch}' → push index {i}, stack={stack}")
    elif ch == ')':
        if stack:
            top = stack.pop()
            print(f"  i={i} '{ch}' → matched with '(' at {top}, stack={stack}")
        else:
            to_remove.add(i)
            print(f"  i={i} '{ch}' → unmatched, remove index {i}")
    else:
        print(f"  i={i} '{ch}' → letter, skip")

to_remove.update(stack)
print(f"  Unmatched '(' at: {stack} → also remove")
print(f"  to_remove = {sorted(to_remove)}")
result = "".join(ch for i, ch in enumerate(s) if i not in to_remove)
print(f"  Result: '{result}'")


# ============================================
# TESTS
# ============================================

print("\n--- Minimum Remove Parentheses ---")
print(min_remove_to_make_valid("lee(t(c)o)de)"))   # "lee(t(c)o)de"
print(min_remove_to_make_valid("a)b(c)d"))          # "ab(c)d"
print(min_remove_to_make_valid("))(("))             # ""
print(min_remove_to_make_valid("(a(b(c)d)"))        # "a(b(c)d)"
