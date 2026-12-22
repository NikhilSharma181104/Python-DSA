"""
Boyer-Moore Algorithm — Bad Character Heuristic
Pattern matching: O(n/m) best case, O(n*m) worst.

Input:  text="ABAAABCD", pattern="ABC"
Output: [4]

Core idea:
  Right-to-left match karo (pattern ko right se start karo).
  Mismatch pe: Bad Character table use karke bada skip karo.

Bad Character heuristic:
  Mismatch ke waqt text ka character note karo.
  Pattern mein woh character kitna peeche hai?
  Itna shift karo.

Time: O(n/m) best (large alphabet), O(n*m) worst
Space: O(alphabet_size)
"""

# ============================================
# BUILD BAD CHARACTER TABLE
# ============================================

def build_bad_char_table(pattern):
    """
    Har character ke liye: uski pattern mein last occurrence.
    If character not in pattern → -1 (shift by full pattern length).

    Time: O(m), Space: O(256) for ASCII
    """
    bad_char = [-1] * 256   # ASCII
    for i in range(len(pattern)):
        bad_char[ord(pattern[i])] = i
    return bad_char


# ============================================
# BOYER-MOORE (Bad Character only)
# ============================================

def boyer_moore(text, pattern):
    """
    Right-to-left match.
    Mismatch at position j:
      bad_char_shift = j - bad_char[text[i+j]]
      (how many positions to shift so mismatched char aligns)
    Minimum shift = 1 (never go backward).

    Time: O(n*m) worst, O(n/m) best (large alphabet, no repeats)
    Space: O(256)
    """
    n, m = len(text), len(pattern)
    if not pattern: return []

    bad_char = build_bad_char_table(pattern)
    matches = []
    s = 0   # shift of pattern w.r.t. text

    while s <= n - m:
        j = m - 1   # start from right of pattern

        # Match right-to-left
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            matches.append(s)
            # Shift: next character in text after match
            shift = m - bad_char[ord(text[s + m])] if s + m < n else 1
            s += shift
        else:
            # Shift so bad char in text aligns with its last occurrence in pattern
            shift = max(1, j - bad_char[ord(text[s + j])])
            s += shift

    return matches


# ============================================
# TESTS
# ============================================

print("--- Boyer-Moore (Bad Character) ---")
print(boyer_moore("ABAAABCD", "ABC"))           # [4]
print(boyer_moore("AABABAB", "AB"))             # [1, 3, 5]
print(boyer_moore("GEEKS FOR GEEKS", "GEEK"))   # [0, 10]
print(boyer_moore("ABC", "D"))                  # []

print("\n--- Algorithm Comparison ---")
print("""
Algorithm    | Best     | Worst    | Space | Key Idea
-------------|----------|----------|-------|---------------------------
Naive        | O(n)     | O(n*m)   | O(1)  | Check every position
KMP          | O(n+m)   | O(n+m)   | O(m)  | LPS table, skip on mismatch
Rabin-Karp   | O(n+m)   | O(n*m)   | O(1)  | Rolling hash
Z-Algorithm  | O(n+m)   | O(n+m)   | O(n+m)| Z-array prefix matching
Boyer-Moore  | O(n/m)   | O(n*m)   | O(256)| Right-to-left + bad char skip
""")
