"""
String Operations
Concatenation, repetition, membership, comparison

Time: O(n+m) for concatenation, O(n) for membership
"""

# ============================================
# CONCATENATION (Strings jodna)
# Time: O(n + m)
# ============================================

s1 = "Hello"
s2 = "World"

# + operator
result = s1 + " " + s2
print("Concatenation (+):", result)

# += operator
s = "Hello"
s += " World"
print("+= operator:", s)
 
# join() — multiple strings jodne ka best way
words = ["Hello", "World", "Python"]
result = " ".join(words)
print("join():", result)

# join vs + (performance)
"""
+ operator: Har baar naya string banata hai — O(n^2) for n strings
join():     Ek baar mein sab jodta hai — O(n) total
Isliye loop mein join() use karo, + nahi!
"""

# ============================================
# REPETITION (String repeat karna)
# Time: O(n * k)
# ============================================

s = "ab"
print("\n--- Repetition ---")
print("'ab' * 3:", s * 3)    # ababab
print("'-' * 20:", '-' * 20) # separator banane ke liye useful

# ============================================
# MEMBERSHIP (Character/substring check)
# Time: O(n)
# ============================================

s = "Hello World"
print("\n--- Membership ---")
print("'Hello' in s:", 'Hello' in s)       # True
print("'hello' in s:", 'hello' in s)       # False (case sensitive!)
print("'xyz' in s:", 'xyz' in s)           # False
print("'xyz' not in s:", 'xyz' not in s)   # True

# ============================================
# COMPARISON (String compare karna)
# Lexicographic order (dictionary order)
# ============================================

print("\n--- Comparison ---")
print("'apple' == 'apple':", 'apple' == 'apple')  # True
print("'apple' == 'Apple':", 'apple' == 'Apple')  # False (case sensitive)
print("'apple' < 'banana':", 'apple' < 'banana')  # True (a < b)
print("'b' > 'a':", 'b' > 'a')                    # True (ASCII: b=98, a=97)
print("'abc' < 'abd':", 'abc' < 'abd')             # True (c < d)

# ============================================
# LENGTH
# Time: O(1) — Python stores length internally
# ============================================

print("\n--- Length ---")
s = "Hello"
print("len('Hello'):", len(s))    # 5
print("len(''):", len(""))        # 0
print("len('  '):", len("  "))    # 2 (spaces count!)

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Count vowels in a string
# Input: s = "Hello World"
# Output: 3 (e, o, o)
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count

# Problem 2 (Easy): Check if string is palindrome
# Input: s = "racecar"
# Output: True
# Input: s = "hello"
# Output: False
def is_palindrome(s):
    return s == s[::-1]

# --- Test ---
print("\n--- Problems ---")
print("count_vowels('Hello World'):", count_vowels("Hello World"))  # 3
print("is_palindrome('racecar'):", is_palindrome("racecar"))        # True
print("is_palindrome('hello'):", is_palindrome("hello"))            # False
print("is_palindrome('madam'):", is_palindrome("madam"))            # True
