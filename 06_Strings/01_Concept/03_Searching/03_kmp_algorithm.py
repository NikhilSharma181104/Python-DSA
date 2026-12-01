"""
KMP Algorithm (Knuth-Morris-Pratt)
Efficient pattern matching - O(n + m)

Naive se better kyun?
Naive: mismatch hone pe sab kuch reset karta hai
KMP:   mismatch hone pe prefix table use karke skip karta hai

Time: O(n + m) - n = text, m = pattern
Space: O(m) - prefix table ke liye
"""

# ============================================
# STEP 1: Build Prefix Table (LPS Array)
# LPS = Longest Proper Prefix which is also Suffix
# ============================================

"""
LPS kya hai?

Pattern: "a b a b c"
          0 1 2 3 4

LPS[0] = 0  → "a"     → no proper prefix = suffix
LPS[1] = 0  → "ab"    → prefix "a", suffix "b" → no match
LPS[2] = 1  → "aba"   → prefix "a", suffix "a" → match! length=1
LPS[3] = 2  → "abab"  → prefix "ab", suffix "ab" → match! length=2
LPS[4] = 0  → "ababc" → no match

LPS = [0, 0, 1, 2, 0]

Iska matlab: mismatch hone pe kitne characters skip kar sakte hain
"""

def build_lps(pattern):
    """
    LPS (prefix) table banao
    Time: O(m)
    Space: O(m)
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
                length = lps[length - 1]  # try shorter prefix
                # i nahi badhate - same i pe dobara try
            else:
                lps[i] = 0
                i += 1

    return lps

# ============================================
# STEP 2: KMP Search
# ============================================

def kmp_search(text, pattern):
    """
    KMP algorithm se pattern dhundo
    Time: O(n + m)
    Space: O(m)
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
            # Pattern found at index i - j
            result.append(i - j)
            j = lps[j - 1]   # next match ke liye reset

        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]   # skip using LPS
            else:
                i += 1

    return result

# ============================================
# TEST
# ============================================

print("--- KMP Search ---")

text = "aabaabaabaab"
pattern = "aab"
lps = build_lps(pattern)
print(f"Pattern: '{pattern}'")
print(f"LPS table: {lps}")
result = kmp_search(text, pattern)
print(f"Found at indices: {result}")  # [0, 3, 6, 9]

print()
text = "hello world hello"
pattern = "hello"
result = kmp_search(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 12]

print()
text = "abcdef"
pattern = "xyz"
result = kmp_search(text, pattern)
print(f"Found at indices: {result}")  # []

# ============================================
# COMPARISON: Naive vs KMP
# ============================================

"""
NAIVE:
- Time: O(n * m)
- Space: O(1)
- Simple to understand
- Good for small inputs

KMP:
- Time: O(n + m)
- Space: O(m)
- Better for large inputs
- Requires LPS table understanding

For beginners: Understand naive first, then KMP
For interviews: Know both, implement KMP if asked
"""

print("\n--- LPS Examples ---")
for p in ["aabaa", "abcabc", "aaaa", "abcd","abcdeabfabc", "aabcadaabe", "aaaabaacd"]:
    print(f"Pattern '{p}' → LPS: {build_lps(p)}")
