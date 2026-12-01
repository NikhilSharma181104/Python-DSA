"""
Reverse Words in a String
LeetCode 151 — https://leetcode.com/problems/reverse-words-in-a-string/

Problem:
String mein words ka order reverse karo.
Leading/trailing spaces remove karo, multiple spaces ko single space karo.

Input: s = "the sky is blue"
Output: "blue is sky the"

Input: s = "  hello world  "
Output: "world hello"

Input: s = "a good   example"
Output: "example good a"
"""

def reverse_words(s):
    words = s.split()          # split() automatically handles multiple spaces
    return ' '.join(reversed(words))

print("--- Reverse Words ---")
print(reverse_words("the sky is blue"))    # "blue is sky the"
print(reverse_words("  hello world  "))    # "world hello"
print(reverse_words("a good   example"))  # "example good a"
