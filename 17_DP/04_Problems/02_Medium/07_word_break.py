# ============================================================
# Word Break  (LeetCode 139 - Medium)
# ============================================================
# Can s be segmented using words from wordDict?
# dp[i] = True if s[:i] can be formed from wordDict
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
    for s, d, exp in [("leetcode",["leet","code"],True),
                      ("applepenapple",["apple","pen"],True),
                      ("catsandog",["cats","dog","sand","cat","an"],False)]:
        r = word_break(s, d)
        print(f"  '{s}': {r}  {'✓' if r==exp else '✗'}")
