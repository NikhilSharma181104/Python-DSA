"""
Z-Algorithm — Linear Pattern Matching
Z-array based string matching in O(n+m).

Input:  text="AABXAAABXB", pattern="AABX"
Output: [0, 5]

Z-array Z[i] = longest substring starting from S[i]
               which is also a PREFIX of S.

Pattern matching trick:
  Concatenate: pattern + '$' + text
  Compute Z-array.
  If Z[i] == len(pattern) → match found!

Time: O(n + m), Space: O(n + m)
"""

def build_z_array(s):
    """
    Z[i] = length of longest common prefix of s and s[i:].
    Z[0] = len(s) by convention (or 0).

    Two pointers [l, r] track the rightmost Z-box.
    Z-box = window [l, r] where s[l..r] is a prefix of s.

    Time: O(n), Space: O(n)
    """
    n = len(s)
    z = [0] * n
    z[0] = n
    l = r = 0

    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])   # use previously computed Z
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1   # extend match
        if i + z[i] > r:
            l, r = i, i + z[i]   # update Z-box

    return z


def z_search(text, pattern):
    """
    Concatenate pattern + '$' + text.
    Z[i] == len(pattern) → match at i - len(pattern) - 1 in text.

    '$' ensures Z values won't exceed pattern length.

    Time: O(n + m), Space: O(n + m)
    """
    if not pattern or not text:
        return []

    concat = pattern + '$' + text
    z = build_z_array(concat)
    m = len(pattern)
    matches = []

    for i in range(m + 1, len(concat)):
        if z[i] == m:
            matches.append(i - m - 1)   # position in original text

    return matches


# ============================================
# TRACE
# ============================================

print("--- Z-Array Trace: 'AABXAAB' ---")
s = "AABXAAB"
z = build_z_array(s)
for i in range(len(s)):
    print(f"  Z[{i}] ('{s[i]}'): {z[i]}  {'← ' + s[i:i+z[i]] if z[i] > 0 else ''}")

print("\n--- Pattern Matching with Z ---")
text = "AABXAAABXB"
pattern = "AABX"
concat = pattern + '$' + text
z_full = build_z_array(concat)
print(f"  Concat: '{concat}'")
print(f"  Z-array: {z_full}")
print(f"  Matches at: {z_search(text, pattern)}")


# ============================================
# TESTS
# ============================================

print("\n--- Z Algorithm ---")
print(z_search("AABXAAABXB", "AABX"))          # [0, 5] wait check
print(z_search("AABAACAADAABAABA", "AABA"))     # [0, 9, 12]
print(z_search("ABCABCABC", "ABC"))             # [0, 3, 6]
print(z_search("XYZ", "A"))                     # []
