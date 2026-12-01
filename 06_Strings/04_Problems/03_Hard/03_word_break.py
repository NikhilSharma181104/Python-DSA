"""
Word Break
LeetCode 139 — https://leetcode.com/problems/word-break/

Given a string s and a dictionary wordDict, return true if s can be
segmented into a space-separated sequence of dictionary words.

Input:  s = "leetcode", wordDict = ["leet","code"]
Output: True  ("leet" + "code")

Input:  s = "applepenapple", wordDict = ["apple","pen"]
Output: True  ("apple" + "pen" + "apple")

Input:  s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: False

Approach: Sliding Window + HashSet lookup
- wordSet mein saare words daalo (O(1) lookup)
- Har possible split point pe check karo
- dp[i] = True means s[0:i] can be segmented

Time: O(n²)
Space: O(n + m) — dp array + word set
"""

# ============================================
# APPROACH 1: DP (Bottom-Up)
# ============================================

def word_break(s, wordDict):
    """
    dp[i] = True means s[0:i] can be segmented.

    For each position i, check all j < i:
      if dp[j] is True AND s[j:i] is in wordDict → dp[i] = True

    Time: O(n²)
    Space: O(n)
    """
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True   # empty string is always valid

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break   # no need to check further

    return dp[n]


# ============================================
# APPROACH 2: Sliding Window with max word length optimization
# ============================================

def word_break_optimized(s, wordDict):
    """
    Same DP but only check substrings up to max word length.
    Reduces inner loop from O(n) to O(max_len).

    Time: O(n * max_len)
    Space: O(n)
    """
    word_set = set(wordDict)
    max_len = max(len(w) for w in wordDict) if wordDict else 0
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


# ============================================
# TRACE
# ============================================

print("--- Trace: 'leetcode', ['leet','code'] ---")
s = "leetcode"
wordDict = ["leet", "code"]
word_set = set(wordDict)
n = len(s)
dp = [False] * (n + 1)
dp[0] = True

for i in range(1, n + 1):
    for j in range(i):
        if dp[j] and s[j:i] in word_set:
            dp[i] = True
            print(f"  dp[{i}] = True  (s[{j}:{i}] = '{s[j:i]}', dp[{j}] = True)")
            break

print(f"dp = {dp}")
print(f"Result: {dp[n]}")


# ============================================
# TESTS
# ============================================

print("\n--- Word Break ---")
print(word_break("leetcode", ["leet", "code"]))                          # True
print(word_break("applepenapple", ["apple", "pen"]))                     # True
print(word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))   # False
print(word_break("a", ["a"]))                                            # True
print(word_break("aaaaaaa", ["aaaa", "aaa"]))                            # True
