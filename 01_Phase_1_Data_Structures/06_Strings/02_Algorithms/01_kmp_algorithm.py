"""
KMP — Knuth-Morris-Pratt Algorithm
Pattern matching in O(n+m) time.

Input:  text="aabxaabxcaabxaabxaxaabxaabxax", pattern="aabxaabxax"
Output: [0, 14]  (pattern found at these indices)

Core idea:
  LPS (Longest Proper Prefix which is also Suffix) table banao.
  Mismatch pe: LPS table se skip karo — characters re-examine nahi karne.

Time: O(n + m), Space: O(m) for LPS
"""

# ============================================
# BUILD LPS TABLE
# ============================================

def build_lps(pattern):
    """
    LPS[i] = length of longest proper prefix of pattern[0..i]
             which is also a suffix.

    'AABAA':
      i=0 'A':  LPS=0 (no proper prefix)
      i=1 'AA': LPS=1 ('A' is prefix and suffix)
      i=2 'AAB':LPS=0 (no match)
      i=3 'AABA':LPS=1 ('A')
      i=4 'AABAA':LPS=2 ('AA')
    LPS = [0, 1, 0, 1, 2]

    Time: O(m), Space: O(m)
    """
    m = len(pattern)
    lps = [0] * m
    length = 0   # length of previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]   # fallback
            else:
                lps[i] = 0
                i += 1

    return lps


# ============================================
# KMP SEARCH
# ============================================

def kmp_search(text, pattern):
    """
    LPS table use karo:
    - Match: dono pointers aage
    - Mismatch with j>0: j = lps[j-1] (skip, don't restart)
    - Mismatch with j=0: i aage
    - j == m: full match found!

    Time: O(n + m), Space: O(m)
    """
    if not pattern or not text:
        return []

    lps = build_lps(pattern)
    matches = []
    n, m = len(text), len(pattern)
    i = j = 0   # i = text pointer, j = pattern pointer

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:
            matches.append(i - j)   # match found at index i-j
            j = lps[j - 1]          # look for next match
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]      # skip using LPS
            else:
                i += 1

    return matches


# ============================================
# TRACE
# ============================================

print("--- LPS Table Trace: 'AABAABAAB' ---")
pat = "AABAABAAB"
lps = build_lps(pat)
for i, (ch, l) in enumerate(zip(pat, lps)):
    print(f"  [{i}] '{ch}': LPS={l}")

print("\n--- KMP Search Trace ---")
text = "AABAABAAB"
pattern = "AABA"
matches = kmp_search(text, pattern)
print(f"  Text:    '{text}'")
print(f"  Pattern: '{pattern}'")
print(f"  Found at: {matches}")


# ============================================
# TESTS
# ============================================

print("\n--- KMP Algorithm ---")
print(kmp_search("AABAACAADAABAABA", "AABA"))   # [0, 9, 12]
print(kmp_search("aabxaabxcaabxaabxax", "aabxaabxax")) # [9]
print(kmp_search("AAAA", "AA"))                  # [0, 1, 2]
print(kmp_search("ABC", "D"))                    # []
print(kmp_search("", "A"))                       # []
