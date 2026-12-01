"""
Palindromic Substrings — Count All
LeetCode 647 — https://leetcode.com/problems/palindromic-substrings/

Input:  "abc"
Output: 3  (a, b, c — each single char is a palindrome)

Input:  "aaa"
Output: 6  (a, a, a, aa, aa, aaa)

Approach: Expand Around Center — count instead of track max

Time: O(n²)
Space: O(1)
"""

# ============================================
# SOLUTION
# ============================================

def count_substrings(s):
    """
    Har center se expand karo.
    Jitni baar expand successful hoti hai = utne palindromes.

    Time: O(n²)
    Space: O(1)
    """
    count = 0

    def expand_count(l, r):
        nonlocal count
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1   # valid palindrome mila
            l -= 1
            r += 1

    for i in range(len(s)):
        expand_count(i, i)       # odd length
        expand_count(i, i + 1)   # even length

    return count


# ============================================
# BRUTE FORCE (for understanding)
# ============================================

def count_substrings_brute(s):
    """
    Har possible substring check karo.
    Time: O(n³), Space: O(1)
    """
    def is_palindrome(sub):
        return sub == sub[::-1]

    count = 0
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n + 1):
            if is_palindrome(s[i:j]):
                count += 1
    return count


# ============================================
# TRACE
# ============================================

print("--- Trace: 'aaa' ---")
s = "aaa"
for i in range(len(s)):
    # Odd
    l, r = i, i
    while l >= 0 and r < len(s) and s[l] == s[r]:
        print(f"  Palindrome found: '{s[l:r+1]}' (center={i}, odd)")
        l -= 1
        r += 1
    # Even
    l, r = i, i + 1
    while l >= 0 and r < len(s) and s[l] == s[r]:
        print(f"  Palindrome found: '{s[l:r+1]}' (center={i}-{i+1}, even)")
        l -= 1
        r += 1


# ============================================
# TESTS
# ============================================

print("\n--- Count Palindromic Substrings ---")
print(count_substrings("abc"))    # 3
print(count_substrings("aaa"))    # 6
print(count_substrings("racecar"))# 10
print(count_substrings("a"))      # 1

print("\n--- Brute Force Verification ---")
print(count_substrings_brute("abc"))    # 3
print(count_substrings_brute("aaa"))    # 6
