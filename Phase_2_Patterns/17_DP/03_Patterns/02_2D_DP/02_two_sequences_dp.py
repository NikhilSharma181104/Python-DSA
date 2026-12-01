# ============================================================
# Two Sequences DP Problems
# ============================================================
# dp[i][j] considers first i chars of s1 and first j of s2.

from typing import List


# ----------------------------------------------------------
# 1. Longest Common Subsequence  (LeetCode 1143 - Medium)
# ----------------------------------------------------------
# if s1[i-1]==s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
# else:                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
# ----------------------------------------------------------
def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    prev = [0] * (n + 1)
    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev = curr
    return prev[n]


# ----------------------------------------------------------
# 2. Interleaving String  (LeetCode 97 - Medium)
# ----------------------------------------------------------
# Is s3 formed by interleaving s1 and s2?
# dp[i][j] = True if s3[:i+j] can be formed from s1[:i] and s2[:j]
#
# dp[i][j] = (dp[i-1][j] and s1[i-1]==s3[i+j-1])  ← use char from s1
#           OR (dp[i][j-1] and s2[j-1]==s3[i+j-1])  ← use char from s2
# ----------------------------------------------------------
def is_interleave(s1: str, s2: str, s3: str) -> bool:
    m, n = len(s1), len(s2)
    if m + n != len(s3):
        return False

    dp = [False] * (n + 1)
    dp[0] = True

    # Fill first row (using only s2)
    for j in range(1, n + 1):
        dp[j] = dp[j-1] and s2[j-1] == s3[j-1]

    for i in range(1, m + 1):
        dp[0] = dp[0] and s1[i-1] == s3[i-1]
        for j in range(1, n + 1):
            dp[j] = (dp[j]   and s1[i-1] == s3[i+j-1]) or \
                    (dp[j-1] and s2[j-1] == s3[i+j-1])

    return dp[n]


# ----------------------------------------------------------
# 3. Distinct Subsequences  (LeetCode 115 - Hard)
# ----------------------------------------------------------
# Count distinct subsequences of s that equal t.
# s="rabbbit", t="rabbit"  →  3
#
# if s[i-1]==t[j-1]: dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
#                    (use s[i-1] to match t[j-1]) + (skip s[i-1])
# else:              dp[i][j] = dp[i-1][j]   (skip s[i-1])
# ----------------------------------------------------------
def num_distinct(s: str, t: str) -> int:
    m, n = len(s), len(t)
    dp   = [0] * (n + 1)
    dp[0] = 1   # empty t: 1 way (delete everything)

    for i in range(1, m + 1):
        # traverse j backwards to avoid using dp[i][j-1] instead of dp[i-1][j-1]
        for j in range(n, 0, -1):
            if s[i-1] == t[j-1]:
                dp[j] += dp[j-1]

    return dp[n]


# ----------------------------------------------------------
# 4. Edit Distance  (LeetCode 72 - Hard) — space-optimised
# ----------------------------------------------------------
def edit_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr    = [0] * (n + 1)
        curr[0] = i
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev = curr
    return prev[n]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== LCS ===")
    for t1, t2, exp in [("abcde","ace",3),("abc","abc",3),("abc","def",0)]:
        r = longest_common_subsequence(t1, t2)
        print(f"  LCS('{t1}','{t2}')={r}  {'✓' if r==exp else '✗'}")

    print("\n=== Interleaving String ===")
    for s1,s2,s3,exp in [("aabcc","dbbca","aadbbcbcac",True),
                          ("aabcc","dbbca","aadbbbaccc",False)]:
        r = is_interleave(s1,s2,s3)
        print(f"  '{s1}'+'{s2}'→'{s3}': {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Distinct Subsequences ===")
    for s,t,exp in [("rabbbit","rabbit",3),("babgbag","bag",5)]:
        r = num_distinct(s,t)
        print(f"  num_distinct('{s}','{t}')={r}  {'✓' if r==exp else '✗'}")

    print("\n=== Edit Distance ===")
    for w1,w2,exp in [("horse","ros",3),("intention","execution",5)]:
        r = edit_distance(w1,w2)
        print(f"  edit('{w1}','{w2}')={r}  {'✓' if r==exp else '✗'}")
