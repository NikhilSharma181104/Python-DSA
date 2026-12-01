"""
Two Pointer Examples on Strings
"""

# ============================================
# Example 1: Valid Palindrome (ignore non-alphanumeric)
# LeetCode 125
# ============================================

def valid_palindrome(s):
    """
    "A man, a plan, a canal: Panama" → True
    Time: O(n), Space: O(1)
    """
    l, r = 0, len(s) - 1
    while l < r:
        # Skip non-alphanumeric from left
        while l < r and not s[l].isalnum():
            l += 1
        # Skip non-alphanumeric from right
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True

print("--- Valid Palindrome ---")
print(valid_palindrome("A man, a plan, a canal: Panama"))  # True
print(valid_palindrome("race a car"))                      # False
print(valid_palindrome(" "))                               # True

# ============================================
# Example 2: Reverse Vowels of a String
# LeetCode 345
# ============================================

def reverse_vowels(s):
    """
    "hello" → "holle"
    Two pointers — swap vowels only
    Time: O(n), Space: O(n)
    """
    vowels = set('aeiouAEIOU')
    lst = list(s)
    l, r = 0, len(lst) - 1

    while l < r:
        while l < r and lst[l] not in vowels:
            l += 1
        while l < r and lst[r] not in vowels:
            r -= 1
        if l < r:
            lst[l], lst[r] = lst[r], lst[l]
            l += 1
            r -= 1

    return ''.join(lst)

print("\n--- Reverse Vowels ---")
print(reverse_vowels("hello"))   # holle
print(reverse_vowels("leetcode")) # leotcede

# ============================================
# Example 3: Check if two strings are anagrams using two pointers
# (Sort both, then compare with two pointers)
# ============================================

def is_anagram(s, t):
    """
    "anagram", "nagaram" → True
    Time: O(n log n), Space: O(n)
    """
    if len(s) != len(t):
        return False
    s_sorted = sorted(s)
    t_sorted = sorted(t)
    l = 0
    while l < len(s_sorted):
        if s_sorted[l] != t_sorted[l]:
            return False
        l += 1
    return True

print("\n--- Is Anagram ---")
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
