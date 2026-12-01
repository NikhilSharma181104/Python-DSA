"""
Rabin-Karp Algorithm
String pattern matching using hashing - O(n + m) average case

Naive vs KMP vs Rabin-Karp:
Naive:      O(n * m) - har position check, slow
KMP:        O(n + m) - prefix table use, complex
Rabin-Karp: O(n + m) average - hashing use, simple & elegant

Time: O(n + m) average, O(n * m) worst case (hash collision)
Space: O(1)
"""

# ============================================
# IDEA: Hash-based Matching
# ============================================

"""
Sochna: agar pattern ke hash se text ke sliding window ke hash match karun
to pattern match ho gaya! (hash collision ke alawa)

Text:     "h e l l o   w o r l d"
Pattern:  "l l o"

Window size = 3 (pattern length)

Windows aur unke hash:
- "hel" → hash1
- "ell" → hash2
- "llo" → hash3  ← pattern hash
- "lo " → hash4
- " wo" → hash5
- etc.

Agar window ka hash = pattern hash → POTENTIAL MATCH (verify karo)
"""

# ============================================
# SIMPLE HASH FUNCTION
# ============================================

"""
Hash banana: string ko number mein convert karo
Method: saare ASCII values ka sum

Pattern "llo":
- 'l' = 108
- 'l' = 108
- 'o' = 111
Hash = 108 + 108 + 111 = 327

Text "hel":
- 'h' = 104
- 'e' = 101
- 'l' = 108
Hash = 104 + 101 + 108 = 313

327 ≠ 313 → no match

Yeh hash simple hai, collision zyada hote hain
Production mein polynomial rolling hash use karte hain
"""

def simple_hash(s):
    """
    Simple hash: sum of ASCII values
    Time: O(m)
    """
    return sum(ord(c) for c in s)

# ============================================
# STEP 1: Simple Rabin-Karp (without rolling hash)
# ============================================

def rabin_karp_simple(text, pattern):
    """
    Simple version - har window ka hash compute karo
    Rolling hash nahi, isliye thoda slow
    Time: O(n * m) in worst case, O(n) average
    Space: O(1)
    """
    n = len(text)
    m = len(pattern)
    result = []

    if m == 0 or m > n:
        return result

    pattern_hash = simple_hash(pattern)

    for i in range(n - m + 1):
        window = text[i:i + m]
        window_hash = simple_hash(window)

        # Hash match → verify actual characters (false positive check)
        if window_hash == pattern_hash:
            if window == pattern:
                result.append(i)

    return result

# ============================================
# STEP 2: Rabin-Karp with Rolling Hash (Optimized)
# ============================================

"""
Rolling Hash kya hai?

Text: "h e l l o"
      0 1 2 3 4

Pattern: "llo" (m = 3)

Window 0 ("hel"):  hash = h + e + l
Window 1 ("ell"):  hash = e + l + l
                         = (h + e + l) - h + l
                         = prev_hash - h + l

Intuition: naya window = purana window - first char + new char

Isme O(1) se hash update hota hai, O(m) nahi!

Polynomial Rolling Hash (better):
hash = (char[0] * base^(m-1) + char[1] * base^(m-2) + ... + char[m-1]) % mod

Jab shift karte hain:
new_hash = (old_hash - char[0] * base^(m-1)) * base + char[m]

Yeh avoid karta hash collisions
"""

def rabin_karp_rolling(text, pattern, base=256, mod=101):
    """
    Rabin-Karp with rolling hash - much faster!
    
    base: alphabet size (256 for ASCII)
    mod: prime number for modulo arithmetic (avoid overflow)
    
    Time: O(n + m) average
    Space: O(1)
    """
    n = len(text)
    m = len(pattern)
    result = []

    if m == 0 or m > n:
        return result

    # Precompute base^(m-1) % mod
    pow_base = pow(base, m - 1, mod)

    # Hash of pattern and first window
    pattern_hash = 0
    window_hash = 0

    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % mod
        window_hash = (window_hash * base + ord(text[i])) % mod

    # Slide the window
    for i in range(n - m + 1):
        # Hash match → verify (avoid false positives)
        if window_hash == pattern_hash:
            if text[i:i + m] == pattern:
                result.append(i)

        # Rolling hash for next window
        if i < n - m:
            # Remove first character of current window
            window_hash = (window_hash - ord(text[i]) * pow_base) % mod
            # Add new character
            window_hash = (window_hash * base + ord(text[i + m])) % mod
            # Keep positive (handle negative modulo)
            window_hash = (window_hash + mod) % mod

    return result

# ============================================
# TEST - Simple Version
# ============================================

print("--- Rabin-Karp (Simple Hash) ---")
text = "hello world hello"
pattern = "hello"
result = rabin_karp_simple(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 12]

print()
text = "aabaab"
pattern = "aab"
result = rabin_karp_simple(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 3]

print()
text = "abcdef"
pattern = "xyz"
result = rabin_karp_simple(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # []

# ============================================
# TEST - Rolling Hash Version (Optimized)
# ============================================

print("\n--- Rabin-Karp (Rolling Hash - Optimized) ---")
text = "hello world hello"
pattern = "hello"
result = rabin_karp_rolling(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 12]

print()
text = "aabaab"
pattern = "aab"
result = rabin_karp_rolling(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 3]

print()
text = "abcdef"
pattern = "xyz"
result = rabin_karp_rolling(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # []

print()
text = "banana"
pattern = "ana"
result = rabin_karp_rolling(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [1, 3]

# ============================================
# MULTIPLE PATTERN MATCHING
# ============================================

"""
Rabin-Karp ka best use case!
Multiple patterns dhundo ek baar mein

Naive:      agar 5 patterns hain, to 5 baar search
Rabin-Karp: saare patterns ke hashes precompute karo,
            text mein ek baar iterate karo
"""

def rabin_karp_multiple(text, patterns, base=256, mod=101):
    """
    Multiple patterns find karo efficiently
    Time: O(n + m1 + m2 + ... + mk)
    Space: O(k) where k = number of patterns
    """
    n = len(text)
    result = {pattern: [] for pattern in patterns}

    if not patterns or n == 0:
        return result

    # Compute hashes for all patterns
    pattern_hashes = {}
    for pattern in patterns:
        m = len(pattern)
        if m > n:
            continue
        p_hash = 0
        for i in range(m):
            p_hash = (p_hash * base + ord(pattern[i])) % mod
        pattern_hashes[pattern] = p_hash

    # For each unique pattern length
    unique_lengths = set(len(p) for p in patterns)

    for m in unique_lengths:
        if m > n:
            continue

        pow_base = pow(base, m - 1, mod)
        window_hash = 0

        # Hash of first window
        for i in range(m):
            window_hash = (window_hash * base + ord(text[i])) % mod

        # Slide and match
        for i in range(n - m + 1):
            for pattern in patterns:
                if len(pattern) != m:
                    continue

                if window_hash == pattern_hashes[pattern]:
                    if text[i:i + m] == pattern:
                        result[pattern].append(i)

            # Rolling hash for next window
            if i < n - m:
                window_hash = (window_hash - ord(text[i]) * pow_base) % mod
                window_hash = (window_hash * base + ord(text[i + m])) % mod
                window_hash = (window_hash + mod) % mod

    return result

# ============================================
# TEST - Multiple Patterns
# ============================================

print("\n--- Multiple Pattern Matching ---")
text = "aba bab aab baa"
patterns = ["ab", "ba", "aa"]
result = rabin_karp_multiple(text, patterns)
for pattern, indices in result.items():
    print(f"Pattern '{pattern}': {indices}")

# ============================================
# COMPLEXITY ANALYSIS
# ============================================

"""
Best case:   O(n + m) - no false positives from hash collisions
Worst case:  O(n * m) - hash collisions for every position
Average:     O(n + m) - very few hash collisions

Space: O(1) (or O(k) for multiple patterns)

Advantages:
- Simple to understand & implement
- Fast sliding window using rolling hash
- Great for multiple pattern matching
- Good for very long patterns

Disadvantages:
- Hash collisions cause verification overhead
- Worst case O(n*m) jab collisions zyada hon
- Mod aur base choose karna difficult hota hai

Use cases:
1. Multiple patterns dhundne hon
2. DNA sequence matching (ACTG alphabet)
3. Plagiarism detection
4. Data deduplication
"""

print("\n--- Complexity Summary ---")
print("Simple Hash:   O(n*m) - har window compute karte hain")
print("Rolling Hash:  O(n + m) average - incremental hash update")
print("Multiple:      O(n + m1 + m2 + ...) - sabhi patterns ek sath")
