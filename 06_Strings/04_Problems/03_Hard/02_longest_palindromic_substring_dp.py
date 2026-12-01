"""
Longest Palindromic Substring — DP Approach
LeetCode 5 — https://leetcode.com/problems/longest-palindromic-substring/

Already solved with Expand Around Center in Medium.
Yahan DP approach hai — for learning purposes.

Time: O(n²), Space: O(n²)
"""

def longest_palindrome_dp(s):
    """
    dp[i][j] = True if s[i..j] is palindrome

    Base cases:
    - dp[i][i] = True (single char)
    - dp[i][i+1] = True if s[i] == s[i+1]

    Transition:
    - dp[i][j] = dp[i+1][j-1] AND s[i] == s[j]
    """
    n = len(s)
    if n == 0:
        return ""

    dp = [[False] * n for _ in range(n)]
    start, max_len = 0, 1

    # All single characters are palindromes
    for i in range(n):
        dp[i][i] = True

    # Check length 2
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            start = i
            max_len = 2

    # Check lengths 3 and above
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                if length > max_len:
                    start = i
                    max_len = length

    return s[start:start + max_len]

print("--- Longest Palindromic Substring (DP) ---")
print(longest_palindrome_dp("babad"))    # "bab"
print(longest_palindrome_dp("cbbd"))     # "bb"
print(longest_palindrome_dp("racecar"))  # "racecar"
print(longest_palindrome_dp("abacaba"))  # "abacaba"
