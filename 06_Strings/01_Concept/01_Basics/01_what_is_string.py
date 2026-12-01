"""
String Basics - What is a String?
String kya hai aur uski fundamental properties
"""

# ============================================
# WHAT IS A STRING? (String kya hai?)
# ============================================

"""
String ek sequence of characters hai.
- Characters memory mein ek ke baad ek store hote hain
- Index 0 se start hota hai
- IMMUTABLE hai - ek baar banane ke baad change nahi hoti

Time: O(1) for access by index
Space: O(n) where n = number of characters
"""

# ============================================
# STRING BANANE KE TARIKE
# ============================================

# Single quotes
s1 = 'hello'

# Double quotes
s2 = "world"

# Triple quotes (multiline)
s3 = """This is
a multiline
string"""

# Empty string
s4 = ""

print("s1:", s1)
print("s2:", s2)
print("s3:", s3)
print("s4 (empty):", repr(s4))

# ============================================
# INDEX-BASED ACCESS
# ============================================

s = "Python"

print("\n--- Index-based Access ---")
print("String:", s)
print("First char (index 0):", s[0])    # P
print("Second char (index 1):", s[1])   # y
print("Last char (index -1):", s[-1])   # n
print("Second last (index -2):", s[-2]) # o

"""
Index:    0    1    2    3    4    5
Value:   'P'  'y'  't'  'h'  'o'  'n'
Neg:     -6   -5   -4   -3   -2   -1
"""

# ============================================
# IMMUTABILITY (String change nahi hoti)
# ============================================

print("\n--- Immutability ---")
s = "hello"
print("Original:", s)

# Yeh ERROR dega:
# s[0] = 'H'   # TypeError: 'str' object does not support item assignment

# Sahi tarika - naya string banao
s = 'H' + s[1:]   # "Hello"
print("Modified (new string):", s)

# List se comparison:
lst = [1, 2, 3]
lst[0] = 99   # List mutable hai - yeh kaam karta hai
print("\nList mutable hai:", lst)
print("String immutable hai - naya string banana padta hai")

# ============================================
# STRING PROPERTIES
# ============================================

s = "Hello World"

print("\n--- String Properties ---")
print("String:", s)
print("Length:", len(s))              # O(1)
print("Max char:", max(s))            # O(n) - ASCII value se compare
print("Min char:", min(s))            # O(n)
print("Is 'H' in s?", 'H' in s)      # O(n)
print("Is 'z' in s?", 'z' in s)      # O(n)
print("Count of 'l':", s.count('l')) # O(n)

# ============================================
# STRING vs LIST (Important difference)
# ============================================

"""
STRING:
- Immutable (change nahi ho sakti)
- Characters only
- Hashable (dict key ban sakti hai)
- Comparison: lexicographic

LIST:
- Mutable (change ho sakti hai)
- Any type
- Not hashable
- Comparison: element-wise
"""

# String to list conversion
s = "hello"
lst = list(s)
print("\n--- String vs List ---")
print("String:", s)
print("List:", lst)

# List modify karo, phir wapas string banao
lst[0] = 'H'
modified = ''.join(lst)
print("Modified string:", modified)

# ============================================
# UNICODE & ASCII
# ============================================

print("\n--- Unicode & ASCII ---")
print("ord('A'):", ord('A'))   # 65
print("ord('a'):", ord('a'))   # 97
print("ord('0'):", ord('0'))   # 48
print("chr(65):", chr(65))     # A
print("chr(97):", chr(97))     # a

# Difference between uppercase and lowercase
print("\nDifference (a - A):", ord('a') - ord('A'))  # 32

# ============================================
# PRACTICAL EXAMPLE
# ============================================

print("\n--- Practical Example: Name Processing ---")

full_name = "Raj Kumar Sharma"
print("Full name:", full_name)
print("Length:", len(full_name))
print("First char:", full_name[0])
print("Last char:", full_name[-1])
print("Has space?", ' ' in full_name)

# Count words
words = full_name.split()
print("Number of words:", len(words))
print("First word:", words[0])
print("Last word:", words[-1])

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
String = Sequence of characters
Index 0 se start hota hai
IMMUTABLE - change nahi hoti, naya string banana padta hai
Negative indexing supported (-1 = last char)
len() = O(1), access by index = O(1)
ord() = char to ASCII, chr() = ASCII to char
"""
