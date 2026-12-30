"""
Word Pattern
LeetCode 290 — https://leetcode.com/problems/word-pattern/

Input: pattern = "abba", s = "dog cat cat dog"
Output: True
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

def wordPattern(pattern, s):
    words = s.split()
    if len(pattern) != len(words):
        return False

    pattern1 = [words.index(word) for word in words]
    pattern2 = [pattern.index(char) for char in pattern]
    return pattern1 == pattern2
        

print("--- Word Pattern ---")
print(word_pattern("abba", "dog cat cat dog"))   # True
print(word_pattern("abba", "dog cat cat fish"))  # False
print(word_pattern("aaaa", "dog cat cat dog"))   # False
