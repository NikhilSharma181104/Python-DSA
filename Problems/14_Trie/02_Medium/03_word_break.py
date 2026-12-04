# ============================================================
# Word Break  (LeetCode 139 - Medium)
# ============================================================
# See 02_Algorithms/02_word_break.py for both approaches.
# DP approach shown here (most interview-friendly).
# Time: O(n²)  Space: O(n)
# ============================================================

from typing import List


def word_break(s: str, wordDict: List[str]) -> bool:
    word_set = set(wordDict)
    n        = len(s)
    dp       = [False] * (n + 1)
    dp[0]    = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


if __name__ == "__main__":
    print(word_break("leetcode",      ["leet","code"]))              # True
    print(word_break("applepenapple", ["apple","pen"]))              # True
    print(word_break("catsandog",     ["cats","dog","sand","cat","an"]))  # False
