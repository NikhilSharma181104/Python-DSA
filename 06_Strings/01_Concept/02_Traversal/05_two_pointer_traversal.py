"""
Two Pointer Traversal on Strings
Dono ends se simultaneously traverse karo

Time: O(n)
Space: O(1)
"""

# ============================================
# PATTERN: Two Pointers (Opposite Ends)
# l = 0 (left), r = len-1 (right)
# Move towards center
# ============================================

"""
s = "r a c e c a r"
     ↑           ↑
     l           r

Step 1: s[l]='r', s[r]='r' → match → l++, r--
Step 2: s[l]='a', s[r]='a' → match → l++, r--
Step 3: s[l]='c', s[r]='c' → match → l++, r--
Step 4: l >= r → stop → Palindrome!
"""

# ============================================
# Example 1: Palindrome check using two pointers
# ============================================

def is_palindrome(s):
    """
    Time: O(n), Space: O(1) — no extra string created
    """
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True

print("--- Palindrome (Two Pointer) ---")
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("abba"))     # True

# ============================================
# Example 2: Reverse a string using two pointers
# (Conceptual — strings are immutable, use list)
# ============================================

def reverse_string(s):
    """
    Time: O(n), Space: O(n) — list banani padti hai
    """
    lst = list(s)
    l, r = 0, len(lst) - 1
    while l < r:
        lst[l], lst[r] = lst[r], lst[l]
        l += 1
        r -= 1
    return ''.join(lst)

print("\n--- Reverse String (Two Pointer) ---")
print(reverse_string("hello"))   # olleh
print(reverse_string("Python"))  # nohtyP

# ============================================
# TEMPLATE: Two Pointer on String
# ============================================

"""
TEMPLATE:
---------
l, r = 0, len(s) - 1

while l < r:
    # compare s[l] and s[r]
    if condition:
        return False / do something
    l += 1
    r -= 1

return True / result
"""
