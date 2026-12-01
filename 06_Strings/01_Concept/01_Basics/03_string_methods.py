"""
String Methods
Python ke built-in string methods — DSA mein sabse zyada use hone wale

Time: Most methods O(n)
"""

# ============================================
# CASE METHODS
# ============================================

s = "Hello World"
print("--- Case Methods ---")
print("upper():", s.upper())        # HELLO WORLD
print("lower():", s.lower())        # hello world
print("title():", s.title())        # Hello World (har word capitalize)
print("capitalize():", s.capitalize()) # Hello world (sirf first letter)
print("swapcase():", s.swapcase())  # hELLO wORLD

# ============================================
# STRIP METHODS (Whitespace hatana)
# ============================================

s = "   hello   "
print("\n--- Strip Methods ---")
print("repr original:", repr(s))
print("strip():", repr(s.strip()))    # "hello"
print("lstrip():", repr(s.lstrip())) # "hello   "
print("rstrip():", repr(s.rstrip())) # "   hello"

# Custom characters strip
s2 = "###hello###"
print("strip('#'):", s2.strip('#'))  # hello

# ============================================
# SPLIT & JOIN (Most important for DSA)
# ============================================

print("\n--- Split & Join ---")

# split() — string ko list mein todna
s = "apple,banana,cherry"
lst = s.split(',')
print("split(','):", lst)           # ['apple', 'banana', 'cherry']

s2 = "Hello World Python"
words = s2.split()                  # Default: whitespace pe split
print("split() (whitespace):", words)

# split with maxsplit
s3 = "a:b:c:d"
print("split(':', 2):", s3.split(':', 2))  # ['a', 'b', 'c:d'] (max 2 splits) from left

# join() — list ko string mein jodna
lst = ['Hello', 'World', 'Python']
print("' '.join(lst):", ' '.join(lst))   # Hello World Python
print("'-'.join(lst):", '-'.join(lst))   # Hello-World-Python
print("''.join(lst):", ''.join(lst))     # HelloWorldPython

# ============================================
# FIND & INDEX (Substring dhundna)
# ============================================

s = "Hello World Hello"
print("\n--- Find & Index ---")
print("find('Hello'):", s.find('Hello'))       # 0 (first occurrence)
print("find('xyz'):", s.find('xyz'))           # -1 (not found)
print("rfind('Hello'):", s.rfind('Hello'))     # 12 (last occurrence)
print("index('World'):", s.index('World'))     # 6
# index() vs find(): index() raises ValueError if not found, find() returns -1

# ============================================
# REPLACE
# ============================================

s = "Hello World Hello"
print("\n--- Replace ---")
print("replace('Hello', 'Hi'):", s.replace('Hello', 'Hi'))        # Hi World Hi
print("replace('Hello', 'Hi', 1):", s.replace('Hello', 'Hi', 1)) # Hi World Hello (sirf 1st)

# ============================================
# COUNT
# ============================================

s = "banana"
print("\n--- Count ---")
print("count('a'):", s.count('a'))       # 3
print("count('an'):", s.count('an'))     # 2
print("count('xyz'):", s.count('xyz'))   # 0

# ============================================
# STARTSWITH & ENDSWITH
# ============================================

s = "Hello World"
print("\n--- Starts/Ends With ---")
print("startswith('Hello'):", s.startswith('Hello'))  # True
print("startswith('World'):", s.startswith('World'))  # False
print("endswith('World'):", s.endswith('World'))      # True
print("endswith('Hello'):", s.endswith('Hello'))      # False

# ============================================
# CHECK METHODS (Boolean return karte hain)
# ============================================

print("\n--- Check Methods ---")
print("'hello'.isalpha():", 'hello'.isalpha())     # True — all alphabets
print("'hello1'.isalpha():", 'hello1'.isalpha())   # False
print("'123'.isdigit():", '123'.isdigit())         # True — all digits
print("'12.3'.isdigit():", '12.3'.isdigit())       # False (. allowed nahi)
print("'hello1'.isalnum():", 'hello1'.isalnum())   # True — alphanumeric
print("'   '.isspace():", '   '.isspace())         # True — all spaces
print("'Hello'.isupper():", 'Hello'.isupper())     # False
print("'HELLO'.isupper():", 'HELLO'.isupper())     # True
print("'hello'.islower():", 'hello'.islower())     # True

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Title case karo — har word ka first letter capital
# Input: s = "hello world from python"
# Output: "Hello World From Python"
def title_case_words(s):
    return ' '.join(word.capitalize() for word in s.split())

# Problem 2 (Medium): String se duplicate characters hatao (order preserve karo)
# Input: s = "programming"
# Output: "progamin"
def remove_duplicates_preserve_order(s):
    seen = set()
    result = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            result.append(ch)
    return ''.join(result)

# --- Test ---
print("\n--- Problems ---")
print("title_case_words('hello world from python'):", title_case_words("hello world from python"))
print("remove_duplicates_preserve_order('programming'):", remove_duplicates_preserve_order("programming"))
