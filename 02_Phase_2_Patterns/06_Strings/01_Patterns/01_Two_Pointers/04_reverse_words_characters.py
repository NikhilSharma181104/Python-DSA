"""
Reverse Words / Characters using Two Pointers

Three common reverse problems:
1. Reverse entire string (characters)
2. Reverse word order in a sentence
3. Reverse each word individually

All use Two Pointer technique.
"""

# ============================================
# PROBLEM 1: Reverse Characters (in-place)
# LeetCode 344 — https://leetcode.com/problems/reverse-string/
# Time: O(n), Space: O(1)
# ============================================

"""
Input:  ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

l=0, r=4: swap h↔o → ["o","e","l","l","h"]
l=1, r=3: swap e↔l → ["o","l","l","e","h"]
l=2, r=2: l >= r → stop
"""

def reverse_characters(s):
    """s is a list of characters (strings are immutable)"""
    l, r = 0, len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1

print("--- Reverse Characters ---")
s = list("hello")
reverse_characters(s)
print(''.join(s))   # olleh

s2 = list("Python")
reverse_characters(s2)
print(''.join(s2))  # nohtyP

# ============================================
# PROBLEM 2: Reverse Word Order
# LeetCode 151 — https://leetcode.com/problems/reverse-words-in-a-string/
# Time: O(n), Space: O(n)
# ============================================

"""
Input:  "the sky is blue"
Output: "blue is sky the"

Step 1: split → ["the", "sky", "is", "blue"]
Step 2: two pointer reverse the list
Step 3: join → "blue is sky the"
"""

def reverse_word_order(s):
    words = s.split()   # handles multiple spaces automatically
    l, r = 0, len(words) - 1
    while l < r:
        words[l], words[r] = words[r], words[l]
        l += 1
        r -= 1
    return ' '.join(words)

print("\n--- Reverse Word Order ---")
print(reverse_word_order("the sky is blue"))    # "blue is sky the"
print(reverse_word_order("  hello world  "))    # "world hello"
print(reverse_word_order("a good   example"))   # "example good a"

# ============================================
# PROBLEM 3: Reverse Each Word Individually
# Time: O(n), Space: O(n)
# ============================================

"""
Input:  "Hello World"
Output: "olleH dlroW"

Each word reverse karo, order same rakho.
"""

def reverse_each_word(s):
    words = s.split()
    reversed_words = []
    for word in words:
        lst = list(word)
        l, r = 0, len(lst) - 1
        while l < r:
            lst[l], lst[r] = lst[r], lst[l]
            l += 1
            r -= 1
        reversed_words.append(''.join(lst))
    return ' '.join(reversed_words)

print("\n--- Reverse Each Word ---")
print(reverse_each_word("Hello World"))   # "olleH dlroW"
print(reverse_each_word("I love DSA"))    # "I evol ASD"
