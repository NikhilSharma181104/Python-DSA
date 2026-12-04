"""
Linear Traversal Examples
Common string problems solved using left-to-right traversal
"""

# ============================================
# Example 1: Count vowels and consonants
# ============================================

def count_vowels_consonants(s):
    """
    Time: O(n)
    Space: O(1)
    """
    vowels = 0
    consonants = 0
    for ch in s.lower():
        if ch.isalpha():
            if ch in 'aeiou':
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants

print("--- Count Vowels & Consonants ---")
v, c = count_vowels_consonants("Hello World")
print(f"Vowels: {v}, Consonants: {c}")  # Vowels: 3, Consonants: 7

# ============================================
# Example 2: Remove all spaces
# ============================================

def remove_spaces(s):
    """
    Time: O(n)
    Space: O(n)
    """
    result = []
    for ch in s:
        if ch != ' ':
            result.append(ch)
    return ''.join(result)

print("\n--- Remove Spaces ---")
print(remove_spaces("Hello World Python"))  # HelloWorldPython

# ============================================
# Example 3: Count words in a string
# ============================================

def count_words(s):
    """
    Time: O(n)
    Space: O(1)
    """
    s = s.strip()
    if not s:
        return 0
    count = 1
    for i in range(1, len(s)):
        if s[i] == ' ' and s[i-1] != ' ':
            count += 1
    return count

print("\n--- Count Words ---")
print(count_words("Hello World Python"))   # 3
print(count_words("  Hello   World  "))   # 2

# ============================================
# Example 4: Check if string has all unique characters
# ============================================

def all_unique(s):
    """
    Time: O(n)
    Space: O(n) — set use karte hain
    """
    seen = set()
    for ch in s:
        if ch in seen:
            return False
        seen.add(ch)
    return True

print("\n--- All Unique Characters ---")
print(all_unique("abcdef"))   # True
print(all_unique("abcabc"))   # False

# ============================================
# Example 5: Capitalize first letter of each word
# ============================================

def capitalize_words(s):
    """
    Time: O(n)
    Space: O(n)
    """
    result = []
    capitalize_next = True
    for ch in s:
        if ch == ' ':
            result.append(ch)
            capitalize_next = True
        elif capitalize_next:
            result.append(ch.upper())
            capitalize_next = False
        else:
            result.append(ch)
    return ''.join(result)

print("\n--- Capitalize Words ---")
print(capitalize_words("hello world from python"))  # Hello World From Python
