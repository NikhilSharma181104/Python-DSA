"""
Longest Palindromic Substring
LeetCode 5 — https://leetcode.com/problems/longest-palindromic-substring/

Input:  "babad"
Output: "bab"  (ya "aba" bhi valid)

Input:  "cbbd"
Output: "bb"

Approach: Expand Around Center
- Har character ko center maano
- Odd aur even dono cases handle karo
- Dono taraf expand karo jab tak palindrome rahe

Time: O(n²)
Space: O(1)
"""

# ============================================
# CORE HELPER: Expand Around Center
# ============================================

def expand(s, l, r):
    """
    l aur r se start karke dono taraf expand karo.
    Jab tak s[l] == s[r] aur bounds valid hain.
    Last valid palindrome return karo.
    """
    while l >= 0 and r < len(s) and s[l] == s[r]:
        l -= 1
        r += 1
    # l+1 to r (exclusive) = last valid palindrome
    return s[l + 1:r]


# ============================================
# SOLUTION
# ============================================

def longest_palindrome(s):
    """
    Har index pe do expansions:
    1. Odd  center: expand(i, i)     → "aba" type
    2. Even center: expand(i, i+1)   → "abba" type

    Time: O(n²)
    Space: O(1)
    """
    if not s:
        return ""

    result = ""
    for i in range(len(s)):
        odd  = expand(s, i, i)       # odd length palindrome
        even = expand(s, i, i + 1)   # even length palindrome
        # Keep the longest
        if len(odd) > len(result):
            result = odd
        if len(even) > len(result):
            result = even

    return result


# ============================================
# TRACE
# ============================================

print("--- Trace: 'racecar' ---")
s = "racecar"
for i in range(len(s)):
    odd  = expand(s, i, i)
    even = expand(s, i, i + 1)
    if len(odd) > 1 or len(even) > 1:
        print(f"  center i={i} ('{s[i]}'): odd='{odd}', even='{even}'")


# ============================================
# TESTS
# ============================================

print("\n--- Longest Palindromic Substring ---")
print(longest_palindrome("babad"))    # "bab" or "aba"
print(longest_palindrome("cbbd"))     # "bb"
print(longest_palindrome("a"))        # "a"
print(longest_palindrome("racecar"))  # "racecar"
print(longest_palindrome("abacaba"))  # "abacaba"
print(longest_palindrome("aacabdkacaa"))  # "aca"
