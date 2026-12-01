"""
Find and Replace Pattern
LeetCode 890 — https://leetcode.com/problems/find-and-replace-pattern/

Given a list of words and a pattern, return all words that match the pattern.
A word matches if there is a bijection (one-to-one mapping) between letters.

Input:  words = ["abc","deq","mee","aqq","dkd","ccc"], pattern = "abb"
Output: ["mee","aqq"]

Approach: Normalize both word and pattern to a canonical form,
then compare. Uses dict inversion to ensure bijection.

Time: O(n * k) where n = words, k = word length
Space: O(k)
"""

# ============================================
# HELPER: Normalize a string to canonical form
# ============================================

def normalize(s):
    """
    Har unique character ko 0, 1, 2, ... se map karo.
    "abb" → [0, 1, 1]
    "mee" → [0, 1, 1]
    → same canonical form → match!

    "abc" → [0, 1, 2]
    "def" → [0, 1, 2]
    → match!
    """
    mapping = {}
    counter = 0
    result = []
    for ch in s:
        if ch not in mapping:
            mapping[ch] = counter
            counter += 1
        result.append(mapping[ch])
    return result


# ============================================
# SOLUTION
# ============================================

def find_and_replace_pattern(words, pattern):
    """
    Normalize pattern once.
    Normalize each word and compare.

    Time: O(n * k)
    Space: O(k)
    """
    pat_norm = normalize(pattern)
    return [w for w in words if normalize(w) == pat_norm]


# ============================================
# ALTERNATIVE: Bijection check with two dicts
# ============================================

def matches_pattern(word, pattern):
    """
    Two dicts: word→pattern and pattern→word
    Ensures bijection (one-to-one mapping both ways)
    """
    if len(word) != len(pattern):
        return False
    w_to_p = {}
    p_to_w = {}
    for w, p in zip(word, pattern):
        if w in w_to_p and w_to_p[w] != p:
            return False
        if p in p_to_w and p_to_w[p] != w:
            return False
        w_to_p[w] = p
        p_to_w[p] = w
    return True


# ============================================
# TRACE
# ============================================

print("--- Trace: normalize ---")
for word in ["abb", "mee", "aqq", "abc", "ccc"]:
    print(f"  normalize('{word}') = {normalize(word)}")


# ============================================
# TESTS
# ============================================

print("\n--- Find and Replace Pattern ---")
words = ["abc", "deq", "mee", "aqq", "dkd", "ccc"]
pattern = "abb"
print(find_and_replace_pattern(words, pattern))   # ["mee", "aqq"]

words2 = ["a", "b", "c"]
pattern2 = "a"
print(find_and_replace_pattern(words2, pattern2))  # ["a", "b", "c"]

print("\n--- Bijection Check ---")
print(matches_pattern("mee", "abb"))   # True
print(matches_pattern("abc", "abb"))   # False
print(matches_pattern("aqq", "abb"))   # True
