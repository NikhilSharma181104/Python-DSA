"""
Naive String Search (Brute Force)
Text mein pattern dhundo - har position check karo

Time: O(n * m) - n = text length, m = pattern length
Space: O(1)
"""

# ============================================
# NAIVE SEARCH
# ============================================

"""
Idea:
- Text ke har position i pe jaao
- Wahan se pattern ke saath match karo
- Agar poora pattern match ho gaya → found!

Text:    "h e l l o   w o r l d"
          0 1 2 3 4 5 6 7 8 9 10

Pattern: "l l o"
          0 1 2

i=0: text[0..2] = "hel" ≠ "llo" → no
i=1: text[1..3] = "ell" ≠ "llo" → no
i=2: text[2..4] = "llo" = "llo" → FOUND at index 2!
i=3: text[3..5] = "lo " ≠ "llo" → no
...
"""

def naive_search(text, pattern):
    """
    Returns list of all starting indices where pattern is found
    Time: O(n * m)
    Space: O(1) - result list ke alawa
    """
    n = len(text)
    m = len(pattern)
    result = []

    for i in range(n - m + 1):   # i = 0 to n-m (valid starting positions)
        match = True
        for j in range(m):        # pattern ke har character se compare
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            result.append(i)

    return result

# ============================================
# TEST
# ============================================

print("--- Naive Search ---")
text = "hello world hello"
pattern = "hello"
result = naive_search(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 12]

print()
text = "aabaab"
pattern = "aab"
result = naive_search(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # [0, 3]

print()
text = "abcdef"
pattern = "xyz"
result = naive_search(text, pattern)
print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
print(f"Found at indices: {result}")  # []

# ============================================
# COUNT OCCURRENCES
# ============================================

def count_occurrences(text, pattern):
    return len(naive_search(text, pattern))

print("\n--- Count Occurrences ---")
print(count_occurrences("banana", "an"))  # 2
print(count_occurrences("aaaa", "aa"))    # 3 (overlapping)

# ============================================
# TIME COMPLEXITY ANALYSIS
# ============================================

"""
Best case:  O(n) - pattern nahi milta, first char hi mismatch
Worst case: O(n * m) - "aaaa...a" mein "aaa...ab" dhundna
Average:    O(n) for random text

For DSA interviews: Naive is fine for small inputs
For large inputs: Use KMP (next file)
"""
