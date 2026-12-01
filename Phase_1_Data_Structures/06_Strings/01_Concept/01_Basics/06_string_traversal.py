"""
String Traversal
Character-by-character traverse karne ke tarike

Time: O(n) — har character ek baar visit hota hai
Space: O(1) — extra space nahi chahiye (result ke alawa)
"""

# ============================================
# BASIC FOR LOOP TRAVERSAL
# ============================================

s = "Hello"
print("--- Basic Traversal ---")
for ch in s:
    print(ch, end=' ')
print()

# ============================================
# INDEX-BASED TRAVERSAL
# ============================================

print("\n--- Index-based Traversal ---")
for i in range(len(s)):
    print(f"s[{i}] = {s[i]}")

# ============================================
# ENUMERATE (Index + Character ek saath)
# ============================================

print("\n--- enumerate() ---")
for i, ch in enumerate(s):
    print(f"Index {i}: '{ch}'")

# Custom start index
print("\nenumerate(start=1):")
for i, ch in enumerate(s, start=1):
    print(f"Position {i}: '{ch}'")

# ============================================
# REVERSE TRAVERSAL
# ============================================

s = "Python"
print("\n--- Reverse Traversal ---")

# Method 1: reversed()
for ch in reversed(s):
    print(ch, end=' ')
print()

# Method 2: negative step
for ch in s[::-1]:
    print(ch, end=' ')
print()

# Method 3: negative index
for i in range(len(s) - 1, -1, -1):
    print(s[i], end=' ')
print()

# ============================================
# TWO STRING PARALLEL TRAVERSAL (zip)
# ============================================

s1 = "Hello"
s2 = "World"
print("\n--- zip() Traversal ---")
for c1, c2 in zip(s1, s2):
    print(f"{c1} - {c2}")

# zip stops at shorter string
s3 = "Hi"
s4 = "Hello"
print("\nzip with different lengths:")
for c1, c2 in zip(s3, s4):
    print(f"{c1} - {c2}")  # Only 2 pairs

# ============================================
# FREQUENCY COUNT (Very common in DSA)
# ============================================

s = "programming"
print("\n--- Frequency Count ---")

# Method 1: Dictionary
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print("Frequency dict:", freq)

# Method 2: Array of size 26 (only lowercase letters)
freq_arr = [0] * 26
for ch in s:
    freq_arr[ord(ch) - ord('a')] += 1
print("Frequency array:", freq_arr)
# Access: freq_arr[ord('a') - ord('a')] = freq_arr[0] = count of 'a'

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): First non-repeating character dhundo
# Input: s = "leetcode"
# Output: 'l' (index 0)
# Input: s = "aabb"
# Output: '' (no non-repeating char)
def first_non_repeating(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in s:
        if freq[ch] == 1:
            return ch
    return 'Not Found'

# Problem 2 (Easy): Har character ki count print karo (sorted order mein)
# Input: s = "banana"
# Output: {'a': 3, 'b': 1, 'n': 2}
def count_each_char(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return dict(sorted(freq.items()))

# --- Test ---
print("\n--- Problems ---")
print("first_non_repeating('leetcode'):", first_non_repeating("leetcode"))  # l
print("first_non_repeating('aabb'):", first_non_repeating("aabb"))          # ''
print("count_each_char('banana'):", count_each_char("banana"))
