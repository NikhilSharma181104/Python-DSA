"""
KMP Algorithm — Knuth-Morris-Pratt
Failure Function / LPS Array use karke efficient pattern matching

Time: O(n + m) — n = text length, m = pattern length
Space: O(m) — LPS array ke liye

Naive se better kyun?
Naive: mismatch hone pe j=0 reset karta hai (wasted work)
KMP:   mismatch hone pe LPS table se skip karta hai (no wasted work)
"""

# ============================================
# STEP 1: Build LPS (Failure Function)
# LPS = Longest Proper Prefix which is also Suffix
# ============================================

"""
LPS kya hai?

Pattern: "a b a b c"
          0 1 2 3 4

LPS[i] = length of longest proper prefix of pattern[0..i]
         which is also a suffix of pattern[0..i]

LPS[0] = 0  → "a"     → no proper prefix
LPS[1] = 0  → "ab"    → prefix "a" ≠ suffix "b"
LPS[2] = 1  → "aba"   → prefix "a" = suffix "a" → length 1
LPS[3] = 2  → "abab"  → prefix "ab" = suffix "ab" → length 2
LPS[4] = 0  → "ababc" → no match

LPS = [0, 0, 1, 2, 0]

Matlab: agar index 4 pe mismatch ho, j = LPS[3] = 2 pe jump karo
        (2 characters already matched hain, unhe dobara check mat karo)
"""

def build_lps(pattern):
    """
    LPS (prefix/failure) table banao
    Time: O(m), Space: O(m)
    """
    m = len(pattern)
    lps = [0] * m
    length = 0   # length of previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            # Match mila — extend the prefix-suffix
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                # Try shorter prefix
                length = lps[length - 1]
                # i nahi badhate — same position pe dobara try
            else:
                # Koi prefix-suffix nahi
                lps[i] = 0
                i += 1

    return lps

# ============================================
# STEP 2: KMP Search
# ============================================

"""
Dry Run:
Text:    "a a b a a b a a b c"
          0 1 2 3 4 5 6 7 8 9
Pattern: "a a b a a b c"
          0 1 2 3 4 5 6
LPS:     [0,1,0,1,2,3,0]

i=0,j=0: T[0]='a'=P[0]='a' → match → i=1,j=1
i=1,j=1: T[1]='a'=P[1]='a' → match → i=2,j=2
i=2,j=2: T[2]='b'=P[2]='b' → match → i=3,j=3
i=3,j=3: T[3]='a'=P[3]='a' → match → i=4,j=4
i=4,j=4: T[4]='a'=P[4]='a' → match → i=5,j=5
i=5,j=5: T[5]='b'=P[5]='b' → match → i=6,j=6
i=6,j=6: T[6]='a'≠P[6]='c' → mismatch!
  j = LPS[5] = 3 → jump to j=3 (don't reset to 0!)
i=6,j=3: T[6]='a'=P[3]='a' → match → i=7,j=4
i=7,j=4: T[7]='a'=P[4]='a' → match → i=8,j=5
i=8,j=5: T[8]='b'=P[5]='b' → match → i=9,j=6
i=9,j=6: T[9]='c'=P[6]='c' → match → j=7=m → FOUND at i-j = 9-7 = 3!
"""

def kmp_search(text, pattern):
    """
    Returns list of all starting indices where pattern is found
    Time: O(n + m), Space: O(m)
    """
    n = len(text)
    m = len(pattern)

    if m == 0:
        return [0]

    lps = build_lps(pattern)
    result = []

    i = 0   # text pointer
    j = 0   # pattern pointer

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            # Pattern found!
            result.append(i - j)
            j = lps[j - 1]   # next possible match ke liye

        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]   # LPS use karke skip
            else:
                i += 1

    return result

# ============================================
# TEST
# ============================================

print("--- KMP Algorithm ---")

# LPS examples
print("LPS Table Examples:")
for p in ["aabaa", "ababc", "abcabc", "aaaa", "abcd"]:
    print(f"  Pattern '{p}' → LPS: {build_lps(p)}")

print()
print("Search Results:")
tests = [
    ("hello world hello", "hello", [0, 12]),
    ("aabaabaabaab", "aab", [0, 3, 6, 9]),
    ("aabaabaac", "aabaabc", []),
    ("abcdef", "xyz", []),
    ("aaaa", "aa", [0, 1, 2]),
]

for text, pattern, expected in tests:
    result = kmp_search(text, pattern)
    status = "✓" if result == expected else "✗"
    print(f"  {status} text='{text}', pattern='{pattern}' → {result}")
