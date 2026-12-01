"""
String Conversions
ord(), chr(), int↔str, list↔str — DSA mein bahut kaam aate hain

Time: O(1) for ord/chr, O(n) for list/str conversions
"""

# ============================================
# ord() and chr() — ASCII conversions
# ============================================

print("--- ord() and chr() ---")
print("ord('A'):", ord('A'))   # 65
print("ord('Z'):", ord('Z'))   # 90
print("ord('a'):", ord('a'))   # 97
print("ord('z'):", ord('z'))   # 122
print("ord('0'):", ord('0'))   # 48
print("ord('9'):", ord('9'))   # 57

print()
print("chr(65):", chr(65))     # A
print("chr(97):", chr(97))     # a
print("chr(48):", chr(48))     # 0

# Important differences (DSA mein bahut use hota hai)
print("\n--- Important Differences ---")
print("'a' - 'a' =", ord('a') - ord('a'))  # 0
print("'b' - 'a' =", ord('b') - ord('a'))  # 1
print("'z' - 'a' =", ord('z') - ord('a'))  # 25
print("'A' - 'A' =", ord('A') - ord('A'))  # 0
print("'a' - 'A' =", ord('a') - ord('A'))  # 32

# Character to index (0-25 for a-z)
ch = 'g'
index = ord(ch) - ord('a')
print(f"\n'{ch}' ka index (0-based):", index)  # 6

# Index to character
idx = 6
char = chr(idx + ord('a'))
print(f"Index {idx} ka character:", char)  # g


# ============================================
# int ↔ str CONVERSION
# ============================================

print("\n--- int ↔ str ---")

# str to int
s = "123"
n = int(s)
print(f"int('{s}') = {n}, type: {type(n)}")

# int to str
n = 456
s = str(n)
print(f"str({n}) = '{s}', type: {type(s)}")

# float conversions
print("float('3.14'):", float("3.14"))
print("str(3.14):", str(3.14))

# ============================================
# list ↔ str CONVERSION
# ============================================

print("\n--- list ↔ str ---")

# str to list of characters
s = "hello"
lst = list(s)
print(f"list('{s}') = {lst}")

# list to str
lst = ['h', 'e', 'l', 'l', 'o']
s = ''.join(lst)
print(f"''.join({lst}) = '{s}'")

# Words list to sentence
words = ["Hello", "World"]
sentence = ' '.join(words)
print(f"' '.join({words}) = '{sentence}'")

# Sentence to words list
sentence = "Hello, World, Python"
words = sentence.split(', ')  # Split by comma and space
print(f"'{sentence}'.split() = {words}")

# ============================================
# NUMBER STRING TRICKS (DSA mein common)
# ============================================

print("\n--- Number String Tricks ---")

# Digit sum
n = 12345
digit_sum = sum(int(d) for d in str(n))
print(f"Digit sum of {n}:", digit_sum)  # 15

# Reverse a number using string
n = 12345
reversed_n = int(str(n)[::-1])
print(f"Reverse of {n}:", reversed_n)  # 54321

# Check if number is palindrome
n = 12321
is_pal = str(n) == str(n)[::-1]
print(f"Is {n} palindrome?", is_pal)  # True

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Caesar cipher — har character ko k positions shift karo
# Input: s = "hello", k = 3
# Output: "khoor"
# Only lowercase letters, wrap around (z -> a)
def caesar_cipher(s, k):
    result = []
    for ch in s:
        if ch.isalpha():
            base = ord('a') if ch.islower() else ord('A')
            shifted = chr((ord(ch) - base + k) % 26 + base)
            result.append(shifted)
        else:
            result.append(ch)
    return ''.join(result)

# Problem 2 (Easy): String ke digits ka sum nikalo
# Input: s = "ab12c3d"
# Output: 6 (1 + 2 + 3)
def digit_sum_of_string(s):
    total = 0
    for ch in s:
        if ch.isdigit():
            total += int(ch)
    return total

# --- Test ---
print("\n--- Problems ---")
print("caesar_cipher('hello', 3):", caesar_cipher("hello", 3))       # khoor
print("caesar_cipher('xyz', 3):", caesar_cipher("xyz", 3))           # abc (wrap)
print("digit_sum_of_string('ab12c3d'):", digit_sum_of_string("ab12c3d"))  # 6
