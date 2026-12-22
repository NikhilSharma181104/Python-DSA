"""
Rabin-Karp Algorithm — Rolling Hash Pattern Matching
Average O(n+m) pattern matching using hashing.

Input:  text="GEEKS FOR GEEKS", pattern="GEEK"
Output: [0, 10]

Core idea:
  Pattern ka hash compute karo.
  Text ki har window ka hash compute karo using rolling hash.
  Hash match ho → verify character by character.
  Hash mismatch → window slide karo in O(1).

Rolling Hash:
  h(window) = (h(window_prev) - old_char * base^(m-1)) * base + new_char

Time: O(n+m) average, O(n*m) worst (many hash collisions)
Space: O(1)
"""

# ============================================
# RABIN-KARP
# ============================================

def rabin_karp(text, pattern):
    """
    Rolling hash with mod to prevent integer overflow.

    base = 256 (ASCII chars)
    mod = large prime (minimize collisions)

    Time: O(n+m) average, Space: O(1)
    """
    if not pattern or not text:
        return []

    n, m = len(text), len(pattern)
    base = 256
    mod = 101   # prime number

    # h = base^(m-1) % mod (for removing leading character)
    h = 1
    for _ in range(m - 1):
        h = (h * base) % mod

    # Hash of pattern and first window of text
    pat_hash = 0
    win_hash = 0
    for i in range(m):
        pat_hash = (base * pat_hash + ord(pattern[i])) % mod
        win_hash = (base * win_hash + ord(text[i])) % mod

    matches = []

    for i in range(n - m + 1):
        # Hash match → verify
        if pat_hash == win_hash:
            if text[i:i+m] == pattern:   # verify (avoid false positives)
                matches.append(i)

        # Rolling hash: slide window
        if i < n - m:
            win_hash = (base * (win_hash - ord(text[i]) * h) + ord(text[i+m])) % mod
            if win_hash < 0:
                win_hash += mod

    return matches


# ============================================
# TESTS
# ============================================

print("--- Rabin-Karp ---")
print(rabin_karp("GEEKS FOR GEEKS", "GEEK"))   # [0, 10]
print(rabin_karp("AABAACAADAABAABA", "AABA"))   # [0, 9, 12]
print(rabin_karp("ABCABCABC", "ABC"))           # [0, 3, 6]
print(rabin_karp("ABC", "D"))                   # []
