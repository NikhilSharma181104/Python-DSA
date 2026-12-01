# ============================================================
# Longest Common Subsequence (LCS)
# ============================================================
# Find the length of the longest subsequence present in both strings.
# s1="abcde", s2="ace"  →  3  ("ace")
#
# Recurrence:
#   if s1[i-1] == s2[j-1]:  dp[i][j] = dp[i-1][j-1] + 1
#   else:                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
#
# Table for s1="abcde", s2="ace":
#       ""  a  c  e
#   ""   0  0  0  0
#   a    0  1  1  1
#   b    0  1  1  1
#   c    0  1  2  2
#   d    0  1  2  2
#   e    0  1  2  3   ← answer
#
# Time: O(m*n)  Space: O(m*n) → optimisable to O(n)
# ============================================================

from typing import List


def lcs_length(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp   = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]


def lcs_reconstruct(s1: str, s2: str) -> str:
    """Reconstruct one actual LCS string."""
    m, n = len(s1), len(s2)
    dp   = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # Backtrack
    i, j = m, n
    lcs  = []
    while i > 0 and j > 0:
        if s1[i-1] == s2[j-1]:
            lcs.append(s1[i-1])
            i -= 1; j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(lcs))


def lcs_space_optimised(s1: str, s2: str) -> int:
    """O(n) space — only keep previous row."""
    m, n = len(s1), len(s2)
    prev = [0] * (n + 1)

    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev = curr

    return prev[n]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    cases = [
        ("abcde", "ace",    3),
        ("abc",   "abc",    3),
        ("abc",   "def",    0),
        ("AGGTAB","GXTXAYB",4),
    ]
    for s1, s2, expected in cases:
        l = lcs_length(s1, s2)
        s = lcs_space_optimised(s1, s2)
        r = lcs_reconstruct(s1, s2)
        ok = "✓" if l == expected else "✗"
        print(f"  LCS('{s1}','{s2}') = {l}, seq='{r}'  {ok}")
