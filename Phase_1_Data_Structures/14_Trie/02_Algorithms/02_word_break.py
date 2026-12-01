# ============================================================
# Word Break  (LeetCode 139 - Medium)
# ============================================================
# Given string s and wordDict, return True if s can be
# segmented into words from wordDict.
#
# s = "leetcode", wordDict = ["leet","code"]  →  True
# s = "applepenapple", wordDict = ["apple","pen"]  →  True
# s = "catsandog", wordDict = ["cats","dog","sand","cat","an"]  →  False
#
# Approach 1: DP  (classic)
# dp[i] = True if s[:i] can be segmented
# dp[0] = True (empty string)
# dp[i] = any(dp[j] and s[j:i] in word_set) for j in range(i)
#
# Approach 2: Trie + DP
# Build a trie from wordDict, then for each dp[i] that is True,
# walk the trie from position i and mark dp[i + word_len] = True
# when we hit an is_end node.
#
# Time:  O(n²)   Space: O(n + total_word_chars)
# ============================================================

from typing import List


# ----------------------------------------------------------
# Approach 1: DP with set  (simpler, same complexity)
# ----------------------------------------------------------
def word_break_dp(s: str, word_dict: List[str]) -> bool:
    word_set = set(word_dict)
    n        = len(s)
    dp       = [False] * (n + 1)
    dp[0]    = True   # empty prefix is always valid

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


# ----------------------------------------------------------
# Approach 2: Trie + DP
# ----------------------------------------------------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


def word_break_trie(s: str, word_dict: List[str]) -> bool:
    # Build trie
    root = TrieNode()
    for word in word_dict:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    n  = len(s)
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(n):
        if not dp[i]:
            continue
        # Walk trie from position i
        node = root
        for j in range(i, n):
            ch = s[j]
            if ch not in node.children:
                break
            node = node.children[ch]
            if node.is_end:
                dp[j + 1] = True

    return dp[n]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    cases = [
        ("leetcode",      ["leet","code"],                   True),
        ("applepenapple", ["apple","pen"],                   True),
        ("catsandog",     ["cats","dog","sand","cat","an"],  False),
        ("aaaaaaa",       ["aaaa","aaa"],                    True),
    ]
    print("DP approach:")
    for s, d, expected in cases:
        result = word_break_dp(s, d)
        print(f"  '{s}' → {result}  {'✓' if result==expected else '✗'}")

    print("\nTrie + DP approach:")
    for s, d, expected in cases:
        result = word_break_trie(s, d)
        print(f"  '{s}' → {result}  {'✓' if result==expected else '✗'}")
