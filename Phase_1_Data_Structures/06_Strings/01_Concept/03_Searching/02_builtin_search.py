"""
Python Built-in String Search
find(), index(), in operator, count()

Interview mein yahi use karo jab implementation nahi maanga
Time: O(n) average
"""

text = "hello world hello python"

# ============================================
# in OPERATOR — sirf check karna hai
# ============================================

print("--- 'in' operator ---")
print("'hello' in text:", 'hello' in text)    # True
print("'xyz' in text:", 'xyz' in text)        # False

# ============================================
# find() — index chahiye, -1 if not found
# ============================================

print("\n--- find() ---")
print("find('hello'):", text.find('hello'))       # 0 (first occurrence)
print("find('hello', 1):", text.rfind('hello', 1)) # 12 (search from index 1)
print("find('xyz'):", text.find('xyz'))           # -1 (not found)
print("rfind('hello'):", text.rfind('hello'))     # 12 (last occurrence)

# ============================================
# index() — find() jaisa but ValueError if not found
# ============================================

print("\n--- index() ---")
print("index('world'):", text.index('world'))  # 6
try:
    text.index('xyz')
except ValueError as e:
    print("index('xyz') → ValueError:", e)

# ============================================
# count() — kitni baar aaya
# ============================================

print("\n--- count() ---")
print("count('hello'):", text.count('hello'))  # 2
print("count('l'):", text.count('l'))          # 5
print("count('xyz'):", text.count('xyz'))      # 0

# ============================================
# startswith() / endswith()
# ============================================

print("\n--- startswith / endswith ---")
print("startswith('hello'):", text.startswith('hello'))   # True
print("endswith('python'):", text.endswith('python'))     # True
print("endswith('world'):", text.endswith('world'))       # False

# ============================================
# FIND ALL OCCURRENCES using find()
# ============================================

def find_all(text, pattern):
    """
    find() use karke saare occurrences dhundo
    Time: O(n * occurrences)
    """
    result = []
    start = 0
    while True:
        idx = text.find(pattern, start)
        if idx == -1:
            break
        result.append(idx)
        start = idx + 1   # next position se search karo (overlapping ke liye)
    return result

print("\n--- Find All Occurrences ---")
print(find_all("hello world hello", "hello"))  # [0, 12]
print(find_all("aaaa", "aa"))                  # [0, 1, 2] (overlapping)
print(find_all("abcdef", "xyz"))               # []

# ============================================
# PRACTICAL: Check if pattern exists and where
# ============================================

def search_info(text, pattern):
    idx = text.find(pattern)
    if idx == -1:
        print(f"'{pattern}' not found in text")
    else:
        count = text.count(pattern)
        print(f"'{pattern}' found {count} time(s), first at index {idx}")

print("\n--- Search Info ---")
search_info("hello world hello", "hello")
search_info("hello world", "xyz")
