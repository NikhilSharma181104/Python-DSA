"""
Word Pattern
LeetCode 290 — https://leetcode.com/problems/word-pattern/

Problem:
Pattern string aur words string dono ka structure same hai ya nahi?
Har pattern character exactly ek word se map hona chahiye (bijection).

Input: pattern = "abba", s = "dog cat cat dog"
Output: True → a→dog, b→cat

Input: pattern = "abba", s = "dog cat cat fish"
Output: False → a→dog but last word "fish" ≠ "dog"

Input: pattern = "aaaa", s = "dog cat cat dog"
Output: False → a→dog but also a→cat (conflict)

Input: pattern = "abba", s = "dog dog dog dog"
Output: False → a→dog, b→dog (two chars map to same word)
"""

# ============================================
# APPROACH: Two HashMaps (bijection check)
# Time: O(n), Space: O(n)
# ============================================

"""
Idea:
- char_to_word: pattern char → word
- word_to_char: word → pattern char
- Dono maps consistent hone chahiye (bijection)

"abba" → "dog cat cat dog"
a→dog, dog→a ✓
b→cat, cat→b ✓
b→cat (already mapped), cat→b ✓
a→dog (already mapped), dog→a ✓
Result: True

"abba" → "dog dog dog dog"
a→dog, dog→a ✓
b→dog? But dog already mapped to 'a' → CONFLICT!
Result: False
"""

def word_pattern(pattern, s):
    words = s.split()

    if len(pattern) != len(words):
        return False

    char_to_word = {}
    word_to_char = {}

    for ch, word in zip(pattern, words):
        if ch in char_to_word:
            if char_to_word[ch] != word:
                return False
        else:
            char_to_word[ch] = word

        if word in word_to_char:
            if word_to_char[word] != ch:
                return False
        else:
            word_to_char[word] = ch

    return True

# ============================================
# TEST
# ============================================

print("--- Word Pattern ---")
tests = [
    ("abba", "dog cat cat dog", True),
    ("abba", "dog cat cat fish", False),
    ("aaaa", "dog cat cat dog", False),
    ("abba", "dog dog dog dog", False),
    ("a", "dog", True),
]

for pattern, s, expected in tests:
    result = word_pattern(pattern, s)
    status = "✓" if result == expected else "✗"
    print(f"{status} pattern='{pattern}', s='{s}' → {result}")
