# ============================================================
# Palindrome DP Problems
# ============================================================

from typing import List


# ----------------------------------------------------------
# 1. Palindromic Substrings  (LeetCode 647 - Medium)
# ----------------------------------------------------------
# Count all substrings that are palindromes.
# s = "aaa"  →  6  ("a","a","a","aa","aa","aaa")
#
# dp[i][j] = True if s[i..j] is a palindrome
# Base: dp[i][i]=True (single char), dp[i][i+1]=(s[i]==s[i+1])
# Fill: dp[i][j] = s[i]==s[j] AND dp[i+1][j-1]
# ----------------------------------------------------------
def count_substrings(s: str) -> int:
    n     = len(s)
    dp    = [[False] * n for _ in range(n)]
    count = 0

    # Fill by length
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if length == 1:
                dp[i][j] = True
            elif length == 2:
                dp[i][j] = (s[i] == s[j])
            else:
                dp[i][j] = (s[i] == s[j]) and dp[i+1][j-1]
            if dp[i][j]:
                count += 1

    return count


# Expand-around-centre (O(n²) time, O(1) space)
def count_substrings_expand(s: str) -> int:
    count = 0
    for centre in range(2 * len(s) - 1):
        lo = centre // 2
        hi = lo + (centre % 2)
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            count += 1
            lo -= 1; hi += 1
    return count


# ----------------------------------------------------------
# 2. Longest Palindromic Substring  (LeetCode 5 - Medium)
# ----------------------------------------------------------
def longest_palindrome(s: str) -> str:
    n    = len(s)
    best = s[0]

    for centre in range(2 * n - 1):
        lo = centre // 2
        hi = lo + (centre % 2)
        while lo >= 0 and hi < n and s[lo] == s[hi]:
            if hi - lo + 1 > len(best):
                best = s[lo:hi+1]
            lo -= 1; hi += 1

    return best


# ----------------------------------------------------------
# 3. Longest Palindromic Subsequence  (LeetCode 516 - Medium)
# ----------------------------------------------------------
# Longest subsequence (not necessarily contiguous) that is a palindrome.
# s = "bbbab"  →  4 ("bbbb")
#
# dp[i][j] = longest palindromic subsequence in s[i..j]
# if s[i]==s[j]: dp[i][j] = dp[i+1][j-1] + 2
# else:          dp[i][j] = max(dp[i+1][j], dp[i][j-1])
# ----------------------------------------------------------
def longest_palindromic_subsequence(s: str) -> int:
    n  = len(s)
    dp = [[0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1   # single char

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])

    return dp[0][n-1]


# ----------------------------------------------------------
# 4. Minimum Cut Palindrome Partition  (LeetCode 132 - Hard)
# ----------------------------------------------------------
# Min cuts to partition s into palindromes.
# s = "aab"  →  1  (["aa","b"])
#
# Step 1: Precompute is_palindrome[i][j] in O(n²)
# Step 2: cuts[i] = min cuts for s[:i+1]
#   if s[0..i] is palindrome: cuts[i] = 0
#   else: cuts[i] = min(cuts[j-1] + 1) for all j where s[j..i] is palindrome
# ----------------------------------------------------------
def min_cut(s: str) -> int:
    n  = len(s)
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n):
        is_pal[i][i] = True
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            is_pal[i][j] = (s[i] == s[j]) and (length == 2 or is_pal[i+1][j-1])

    cuts = list(range(n))   # worst case: n-1 cuts
    for i in range(1, n):
        if is_pal[0][i]:
            cuts[i] = 0
            continue
        for j in range(1, i + 1):
            if is_pal[j][i]:
                cuts[i] = min(cuts[i], cuts[j-1] + 1)

    return cuts[n-1]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Palindromic Substrings ===")
    for s, exp in [("abc",3),("aaa",6),("abbc",6)]:
        r1 = count_substrings(s)
        r2 = count_substrings_expand(s)
        ok = "✓" if r1==r2==exp else "✗"
        print(f"  '{s}': dp={r1}, expand={r2}  {ok}")

    print("\n=== Longest Palindromic Substring ===")
    for s, exp in [("babad","bab"),("cbbd","bb")]:
        r = longest_palindrome(s)
        print(f"  '{s}': '{r}'  {'✓' if r==exp else '✗'}")

    print("\n=== Longest Palindromic Subsequence ===")
    for s, exp in [("bbbab",4),("cbbd",2)]:
        r = longest_palindromic_subsequence(s)
        print(f"  '{s}': {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Min Palindrome Cut ===")
    for s, exp in [("aab",1),("a",0),("ab",1),("aaaa",0)]:
        r = min_cut(s)
        print(f"  '{s}': {r}  {'✓' if r==exp else '✗'}")
