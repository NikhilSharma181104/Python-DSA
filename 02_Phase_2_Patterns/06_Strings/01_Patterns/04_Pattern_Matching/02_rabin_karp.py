"""
Rabin-Karp Algorithm — Rolling Hash
Hash use karke pattern matching

Time: O(n + m) average, O(n*m) worst case (hash collisions)
Space: O(1)

KMP se alag kyun?
KMP: character-by-character compare karta hai
Rabin-Karp: hash compare karta hai — multiple patterns ke liye better
"""

# ============================================
# ROLLING HASH CONCEPT
# ============================================

"""
Rolling Hash kya hai?

Normal hash: har window ke liye O(m) time lagta hai
Rolling hash: purani window ka hash use karke naya hash O(1) mein nikalo

Example:
Text: "abcde", Pattern length = 3

Window "abc": hash = a*p^2 + b*p^1 + c*p^0
Window "bcd": hash = b*p^2 + c*p^1 + d*p^0

Rolling:
new_hash = (old_hash - a*p^(m-1)) * p + d
           ↑ remove leftmost char    ↑ add new rightmost char

Yeh O(1) mein hota hai!
"""

# ============================================
# RABIN-KARP IMPLEMENTATION
# ============================================

def rabin_karp(text, pattern):
    """
    Returns list of all starting indices where pattern is found
    Time: O(n + m) average
    Space: O(1)
    """
    n = len(text)
    m = len(pattern)

    if m > n:
        return []

    BASE = 26          # characters (a-z)
    MOD = 10**9 + 7    # large prime to avoid overflow

    # Pattern ka hash aur first window ka hash nikalo
    pattern_hash = 0
    window_hash = 0
    power = 1   # BASE^(m-1) % MOD

    for i in range(m):
        pattern_hash = (pattern_hash * BASE + ord(pattern[i])) % MOD
        window_hash = (window_hash * BASE + ord(text[i])) % MOD
        if i < m - 1:
            power = (power * BASE) % MOD

    result = []

    for i in range(n - m + 1):
        # Hash match → character-by-character verify karo (collision check)
        if window_hash == pattern_hash:
            if text[i:i + m] == pattern:   # O(m) — but rare
                result.append(i)

        # Rolling hash: next window ke liye
        if i < n - m:
            # Remove leftmost char, add new rightmost char
            window_hash = (window_hash - ord(text[i]) * power) % MOD
            window_hash = (window_hash * BASE + ord(text[i + m])) % MOD
            window_hash = (window_hash + MOD) % MOD   # negative handle karo

    return result

# ============================================
# WHY ROLLING HASH IS POWERFUL
# ============================================

"""
Multiple Pattern Search:
- Saare patterns ke hashes ek set mein rakho
- Text ke har window ka hash nikalo
- Agar hash set mein hai → verify karo

Plagiarism Detection:
- Document ke saare k-length substrings ke hashes nikalo
- Dono documents ke hash sets compare karo
- Common hashes = copied content

Yeh KMP se zyada flexible hai!
"""

# ============================================
# TEST
# ============================================

print("--- Rabin-Karp Algorithm ---")

tests = [
    ("hello world hello", "hello", [0, 12]),
    ("aabaabaabaab", "aab", [0, 3, 6, 9]),
    ("abcdef", "xyz", []),
    ("aaaa", "aa", [0, 1, 2]),
    ("abcabcabc", "abc", [0, 3, 6]),
]

for text, pattern, expected in tests:
    result = rabin_karp(text, pattern)
    status = "✓" if result == expected else "✗"
    print(f"  {status} text='{text}', pattern='{pattern}' → {result}")

# ============================================
# BONUS: Multiple Pattern Search
# ============================================

def rabin_karp_multi(text, patterns):
    """
    Multiple patterns ek saath search karo
    """
    result = {}
    for pattern in patterns:
        result[pattern] = rabin_karp(text, pattern)
    return result

print("\n--- Multiple Pattern Search ---")
text = "abcabcxyzabc"
patterns = ["abc", "xyz", "def"]
matches = rabin_karp_multi(text, patterns)
for p, indices in matches.items():
    print(f"  '{p}' found at: {indices}")
