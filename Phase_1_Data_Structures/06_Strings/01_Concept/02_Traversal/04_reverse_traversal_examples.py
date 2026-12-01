"""
Reverse Traversal Examples
Palindrome check, reverse operations
"""

# ============================================
# Example 1: Check if string is palindrome
# ============================================

def is_palindrome(s):
    """
    Compare original with reversed
    Time: O(n), Space: O(n)
    """
    return s == s[::-1]

print("--- Palindrome Check ---")
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("madam"))    # True
print(is_palindrome("a"))        # True
print(is_palindrome(""))         # True

# ============================================
# Example 2: Reverse only words, not characters
# ============================================

def reverse_words(s):
    """
    "Hello World" → "World Hello"
    Time: O(n), Space: O(n)
    """
    words = s.split()
    return ' '.join(reversed(words))

print("\n--- Reverse Words ---")
print(reverse_words("Hello World Python"))  # Python World Hello
print(reverse_words("I love DSA"))          # DSA love I

# ============================================
# Example 3: Reverse each word individually
# ============================================

def reverse_each_word(s):
    """
    "Hello World" → "olleH dlroW"
    Time: O(n), Space: O(n)
    """
    words = s.split()
    return ' '.join(word[::-1] for word in words)

print("\n--- Reverse Each Word ---")
print(reverse_each_word("Hello World"))   # olleH dlroW
print(reverse_each_word("I love DSA"))    # I evol ASD

# ============================================
# Example 4: Check palindrome ignoring spaces and case
# ============================================

def is_palindrome_clean(s):
    """
    "A man a plan a canal Panama" → True
    Time: O(n), Space: O(n)
    """
    # Only keep alphanumeric, convert to lowercase
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]

print("\n--- Palindrome (ignore spaces/case) ---")
print(is_palindrome_clean("A man a plan a canal Panama"))  # True
print(is_palindrome_clean("race a car"))                   # False
print(is_palindrome_clean("Was it a car or a cat I saw")) # True
