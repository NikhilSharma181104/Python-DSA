"""
String Reverse Traversal
Right se left, ek ek character visit karo

Time: O(n)
Space: O(1) — result ke alawa
"""

s = "Hello"

# ============================================
# METHOD 1: reversed() built-in
# ============================================

print("--- reversed() ---")
for ch in reversed(s):
    print(ch, end=' ')
print()

# ============================================
# METHOD 2: Negative step slicing
# ============================================

print("\n--- s[::-1] ---")
for ch in s[::-1]:
    print(ch, end=' ')
print()

# ============================================
# METHOD 3: Negative index loop
# ============================================

print("\n--- Negative index loop ---")
for i in range(len(s) - 1, -1, -1):
    print(f"s[{i}] = '{s[i]}'")

# ============================================
# REVERSE A STRING
# ============================================

print("\n--- Reverse String ---")
s = "Python"

# Method 1: Slicing (simplest)
rev1 = s[::-1]
print("Slicing:", rev1)

# Method 2: reversed() + join
rev2 = ''.join(reversed(s))
print("reversed():", rev2)

# Method 3: Loop
rev3 = ''
for ch in s:
    rev3 = ch + rev3   # prepend
print("Loop:", rev3)

# ============================================
# TEMPLATE: Reverse Traversal
# ============================================

"""
TEMPLATE:
---------
for i in range(len(s) - 1, -1, -1):
    ch = s[i]
    # process ch

# OR simpler:
for ch in reversed(s):
    # process ch

# OR for reverse string:
result = s[::-1]
"""
