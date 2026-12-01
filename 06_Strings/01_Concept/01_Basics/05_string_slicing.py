"""
String Slicing
s[start:end:step] — substring nikalne ka tarika

Time: O(k) where k = size of slice
Space: O(k) — new string banta hai
"""

s = "Hello World"

# ============================================
# BASIC SLICING
# Syntax: s[start:end:step]
# start: inclusive, end: exclusive
# ============================================

print("--- Basic Slicing ---")
print("String:", s)
print("s[0:5]:", s[0:5])    # Hello
print("s[6:11]:", s[6:11])  # World
print("s[6:]:", s[6:])      # World (end tak)
print("s[:5]:", s[:5])      # Hello (start se)
print("s[:]:", s[:])        # Hello World (full copy)

# ============================================
# STEP-BASED SLICING
# ============================================

s = "abcdefgh"
print("\n--- Step-based Slicing ---")
print("s[::2]:", s[::2])    # aceg (every 2nd char)
print("s[::3]:", s[::3])    # adg  (every 3rd char)
print("s[1::2]:", s[1::2])  # bdfh (start from index 1, every 2nd)

# ============================================
# NEGATIVE INDEXING IN SLICING
# ============================================

s = "Hello World"
print("\n--- Negative Indexing ---")
print("s[-5:]:", s[-5:])    # World (last 5 chars)
print("s[:-6]:", s[:-6])    # Hello (except last 6)
print("s[-5:-2]:", s[-5:-2]) # Wor

# ============================================
# REVERSE A STRING (Most common trick!)
# ============================================

s = "Hello"
print("\n--- Reverse ---")
print("s[::-1]:", s[::-1])  # olleH

# Palindrome check using slicing
def is_palindrome(s):
    return s == s[::-1]

print("is_palindrome('racecar'):", is_palindrome("racecar"))  # True
print("is_palindrome('hello'):", is_palindrome("hello"))      # False

# ============================================
# SUBSTRING CHECK
# ============================================

s = "Hello World"
print("\n--- Substring ---")
print("'World' in s:", 'World' in s)    # True
print("s[6:11]:", s[6:11])              # World — slicing se nikalo

# ============================================
# IMPORTANT: Slicing never gives IndexError
# ============================================

s = "Hello"
print("\n--- Safe Slicing ---")
print("s[0:100]:", s[0:100])   # Hello (out of range — no error)
print("s[10:20]:", s[10:20])   # '' (empty string)

# But direct index access gives error:
# print(s[10])  # IndexError!

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Reverse words in a sentence (word order reverse, not chars)
# Input: s = "Hello World Python"
# Output: "Python World Hello"
def reverse_words(s):
    words = s.split()
    return ' '.join(words[::-1])

# Problem 2 (Medium): Check if s2 is a rotation of s1
# Input: s1 = "abcde", s2 = "cdeab"
# Output: True
# Trick: s2 will always be a substring of s1+s1 if it's a rotation
def check_rotation(s1, s2):
    if len(s1) != len(s2):
        return False
    return s2 in (s1 + s1)

# --- Test ---
print("\n--- Problems ---")
print("reverse_words('Hello World Python'):", reverse_words("Hello World Python"))
print("check_rotation('abcde', 'cdeab'):", check_rotation("abcde", "cdeab"))   # True
print("check_rotation('abcde', 'abced'):", check_rotation("abcde", "abced"))   # False
