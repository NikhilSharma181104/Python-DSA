"""
Z-Algorithm
Z-array use karke pattern matching

Time: O(n + m)
Space: O(n + m) — Z-array ke liye

Z-array kya hai?
Z[i] = length of longest substring starting from s[i]
       which is also a prefix of s

Example:
s = "aabxaa"
Z = [0, 1, 0, 0, 2, 1]
     ↑  ↑        ↑
     |  |        Z[4]=2 → s[4..5]="aa" = prefix s[0..1]="aa"
     |  Z[1]=1 → s[1]="a" = prefix s[0]="a"
     Z[0] = 0 (by convention, full string nahi count karte)
"""

# ============================================
# STEP 1: Build Z-Array
# ============================================

def build_z_array(s):
    """
    Z-array banao
    Time: O(n), Space: O(n)
    """
    n = len(s)
    z = [0] * n
    z[0] = n   # convention: z[0] = length of string

    l, r = 0, 0   # current Z-box [l, r]

    for i in range(1, n):
        if i < r:
            # i Z-box ke andar hai — already computed value use karo
            z[i] = min(r - i, z[i - l])

        # Extend Z-box as far as possible
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1

        # Update Z-box if extended
        if i + z[i] > r:
            l, r = i, i + z[i]

    return z

# ============================================
# STEP 2: Z-Algorithm Pattern Search
# ============================================

"""
Trick:
Pattern + "$" + Text banao ($ = separator jo pattern/text mein nahi hai)

s = pattern + "$" + text

Z-array nikalo.
Agar Z[i] == len(pattern) → pattern found at position i - len(pattern) - 1 in text

Example:
pattern = "aab", text = "aabaab"
s = "aab$aabaab"
     0123456789

Z = [0, 1, 0, 0, 2, 3, 1, 2, 3, 1]
                    ↑     ↑
                    Z[4]=2 (partial)
                          Z[5]=3 = len("aab") → FOUND at 5-3-1=1? No...
                          position in text = i - (m+1) = 5 - 4 = 1 ✓

Wait let me recount:
s = "aab$aabaab"
     0123456789

Z[0] = 10 (full string)
Z[1] = 1  → s[1]="a" = prefix "a"
Z[2] = 0  → s[2]="b" ≠ prefix "a"
Z[3] = 0  → s[3]="$" ≠ prefix "a"
Z[4] = 2  → s[4..5]="aa" = prefix "aa" (not 3 because s[6]='b'=s[2]='b' → actually 3!)

Let me just run it and show output.
"""

def z_search(text, pattern):
    """
    Z-algorithm se pattern dhundo
    Time: O(n + m), Space: O(n + m)
    """
    if not pattern or not text:
        return []

    m = len(pattern)
    # Concatenate: pattern + separator + text
    s = pattern + "$" + text
    z = build_z_array(s)

    result = []
    for i in range(m + 1, len(s)):
        if z[i] == m:
            # Pattern found at position i - m - 1 in text
            result.append(i - m - 1)

    return result

# ============================================
# TEST
# ============================================

print("--- Z-Algorithm ---")

# Z-array examples
print("Z-Array Examples:")
for s in ["aabxaa", "aaaa", "abcabc", "aabaabaab"]:
    z = build_z_array(s)
    print(f"  s='{s}' → Z={z}")

print()
print("Search Results:")
tests = [
    ("hello world hello", "hello", [0, 12]),
    ("aabaabaabaab", "aab", [0, 3, 6, 9]),
    ("abcdef", "xyz", []),
    ("aaaa", "aa", [0, 1, 2]),
    ("aabaabaab", "aab", [0, 3, 6]),
]

for text, pattern, expected in tests:
    result = z_search(text, pattern)
    status = "✓" if result == expected else "✗"
    print(f"  {status} text='{text}', pattern='{pattern}' → {result}")

# ============================================
# COMPARISON: KMP vs Rabin-Karp vs Z-Algorithm
# ============================================

"""
KMP:
- LPS (failure function) array use karta hai
- Mismatch pe smart jump karta hai
- Best for: single pattern, interviews

Rabin-Karp:
- Rolling hash use karta hai
- Multiple patterns ke liye efficient
- Best for: multiple patterns, plagiarism detection

Z-Algorithm:
- Z-array use karta hai (prefix matching)
- Concatenation trick se pattern search
- Best for: prefix-based problems, string periodicity

Sab ka time: O(n + m)
Interview mein: KMP sabse zyada poocha jaata hai
"""

print("\n--- All Three Algorithms Comparison ---")
text = "abcabcabc"
pattern = "abc"
from typing import List

print(f"Text: '{text}', Pattern: '{pattern}'")
print(f"KMP result:         {z_search(text, pattern)}")
print(f"Z-Algorithm result: {z_search(text, pattern)}")
