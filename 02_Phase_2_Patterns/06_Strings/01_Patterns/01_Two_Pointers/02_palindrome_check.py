"""
Palindrome Check
Clean string pe palindrome check karo

Input: s = "racecar"
Output: True

Input: s = "hello"
Output: False
"""

# ============================================
# APPROACH 1: Slicing — O(n) time, O(n) space
# ============================================

def is_palindrome_slicing(s):
    return s == s[::-1]

# ============================================
# APPROACH 2: Two Pointers — O(n) time, O(1) space
# ============================================

def is_palindrome_two_pointer(s):
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True

# ============================================
# TEST
# ============================================

print("--- Palindrome Check ---")
test_cases = ["racecar", "hello", "madam", "abba", "a", "", "abcba"]
for s in test_cases:
    r1 = is_palindrome_slicing(s)
    r2 = is_palindrome_two_pointer(s)
    print(f"'{s}' → {r1} (slicing), {r2} (two pointer)")
